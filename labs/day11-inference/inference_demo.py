from transformers import pipeline

generator = pipeline(
    "text-generation",
    model="distilgpt2"
)

prompt = "Fraud detection in banking requires"

result = generator(
    prompt,
    max_new_tokens=40
)

print(result[0]["generated_text"])
