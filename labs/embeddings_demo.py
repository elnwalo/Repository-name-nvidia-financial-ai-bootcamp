from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("all-MiniLM-L6-v2")

sentences = [
    "Customer applied for a mortgage loan.",
    "Client requested home financing.",
    "The weather is beautiful today."
]

embeddings = model.encode(sentences)

similarity = cosine_similarity([embeddings[0]], embeddings)

print(similarity)
