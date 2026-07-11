from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer
from transformers import pipeline


@dataclass(frozen=True)
class Chunk:
    """A searchable piece of a source document."""

    text: str
    source: str
    chunk_id: int


def split_into_paragraphs(text: str, source: str) -> list[Chunk]:
    """Split a document into non-empty paragraph chunks."""

    paragraphs = [
        paragraph.strip()
        for paragraph in text.split("\n\n")
        if paragraph.strip()
    ]

    return [
        Chunk(text=paragraph, source=source, chunk_id=index)
        for index, paragraph in enumerate(paragraphs)
    ]


def load_documents(directory: Path) -> list[Chunk]:
    """Load all text files from a directory and create paragraph chunks."""

    if not directory.exists():
        raise FileNotFoundError(f"Document directory does not exist: {directory}")

    chunks: list[Chunk] = []

    for path in sorted(directory.glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        chunks.extend(split_into_paragraphs(text, path.name))

    if not chunks:
        raise RuntimeError(f"No .txt documents were found in {directory}")

    return chunks


def normalize_rows(vectors: np.ndarray) -> np.ndarray:
    """Normalize vectors so dot product becomes cosine similarity."""

    norms = np.linalg.norm(vectors, axis=1, keepdims=True)
    norms = np.maximum(norms, 1e-12)
    return vectors / norms


def retrieve(
    question: str,
    model: SentenceTransformer,
    chunks: list[Chunk],
    chunk_embeddings: np.ndarray,
    top_k: int = 3,
) -> list[tuple[Chunk, float]]:
    """Return the top-k chunks most semantically similar to the question."""

    question_embedding = model.encode(
        [question],
        convert_to_numpy=True,
    )

    question_embedding = normalize_rows(question_embedding)
    scores = question_embedding @ chunk_embeddings.T

    top_indices = np.argsort(scores[0])[::-1][:top_k]

    return [
        (chunks[index], float(scores[0][index]))
        for index in top_indices
    ]


def build_augmented_prompt(
    question: str,
    retrieved_chunks: list[tuple[Chunk, float]],
) -> str:
    """Build the prompt that would be sent to an LLM."""

    context_sections = []

    for chunk, score in retrieved_chunks:
        context_sections.append(
            f"[Source: {chunk.source}, chunk: {chunk.chunk_id}, "
            f"similarity: {score:.3f}]\n{chunk.text}"
        )

    context = "\n\n".join(context_sections)

    return f"""You are a banking policy assistant.

Answer the question using only the supplied context.
If the context does not contain enough information, say:
"I do not have enough information in the provided documents."

Context:
{context}

Question:
{question}

Answer:
"""


def generate_answer(prompt: str) -> str:
    """Generate an answer from the retrieved context."""

    generator = pipeline(
        task="text2text-generation",
        model="google/flan-t5-small",
    )

    result = generator(
        prompt,
        max_new_tokens=160,
        do_sample=False,
    )

    return result[0]["generated_text"]


def main() -> None:
    document_directory = Path("documents")

    print("Loading embedding model...")
    model = SentenceTransformer("all-MiniLM-L6-v2")

    chunks = load_documents(document_directory)

    print(f"Loaded {len(chunks)} chunks.")

    chunk_texts = [chunk.text for chunk in chunks]
    chunk_embeddings = model.encode(
        chunk_texts,
        convert_to_numpy=True,
    )
    chunk_embeddings = normalize_rows(chunk_embeddings)

    question = input("\nAsk a banking-policy question: ").strip()

    if not question:
        print("No question was entered.")
        return

    results = retrieve(
        question=question,
        model=model,
        chunks=chunks,
        chunk_embeddings=chunk_embeddings,
        top_k=3,
    )

    print("\nTop retrieved chunks:")

    for rank, (chunk, score) in enumerate(results, start=1):
        print(
            f"\n{rank}. Source={chunk.source}, "
            f"chunk={chunk.chunk_id}, similarity={score:.3f}"
        )
        print(chunk.text)

    augmented_prompt = build_augmented_prompt(question, results)

    print("\n" + "=" * 70)
    print("AUGMENTED PROMPT FOR THE LLM")
    print("=" * 70)
    print(augmented_prompt)

    print("\n" + "=" * 70)
    print("GENERATED ANSWER")
    print("=" * 70)

    answer = generate_answer(augmented_prompt)
    print(answer)


if __name__ == "__main__":
    main()
