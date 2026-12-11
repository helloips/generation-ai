import math
import ollama


def cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))


query = "Как создать миграцию в Alembic?"
texts = [
    "Alembic migration tutorial",
    "Как применить изменения моделей SQLAlchemy к базе данных?",
    "Как настроить CORS в FastAPI?"
]

response = ollama.embed(model="qwen3-embedding:0.6b", input=[query, *texts])
query_vector, *text_vectors = response.embeddings

print("длина вектора:", len(query_vector))
print("первые числа:", [round(x, 3) for x in query_vector[:5]])
for text, vector in zip(texts, text_vectors):
    print(f"{cosine(query_vector, vector):.3f}  {text}")
