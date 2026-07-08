from collections import Counter
import re

def simple_tokenize(text):
    """
    Very simple tokenizer:
    - separates words
    - keeps numbers
    - keeps punctuation as separate tokens
    """
    return re.findall(r"\w+|[^\w\s]", text)

def main():
    with open("banking_document.txt", "r", encoding="utf-8") as file:
        text = file.read()

    tokens = simple_tokenize(text)

    print("Original text length in characters:", len(text))
    print("Number of tokens:", len(tokens))
    print("\nFirst 50 tokens:")
    print(tokens[:50])

    print("\nMost common tokens:")
    counts = Counter(tokens)
    for token, count in counts.most_common(20):
        print(f"{token}: {count}")

if __name__ == "__main__":
    main()
