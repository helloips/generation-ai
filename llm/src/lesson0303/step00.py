import chromadb
from chromadb.utils.embedding_functions import OllamaEmbeddingFunction

text = """
Alembic управляет миграциями схемы базы данных в SQLAlchemy. Команда alembic upgrade head применяет все новые миграции.

Сервис заказов разворачивается через Docker Compose. Перед релизом прогоняют миграции и смоук-тесты.

Таймаут запроса к платёжному шлюзу — 10 секунд. После трёх таймаутов подряд запросы к шлюзу останавливаются на минуту.

Redis хранит кэш каталога товаров. Ключ кэша живёт 15 минут, после изменения цены ключ удаляется.
"""
sources = ["db", "deploy", "payments", "cache"]
chunks = [chunk.strip() for chunk in text.split("\n\n") if chunk.strip()]

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection(
    name="service_docs",
    embedding_function=OllamaEmbeddingFunction(model_name="qwen3-embedding:0.6b"),
    configuration={"hnsw": {"space": "cosine"}}
)
collection.upsert(
    ids=[f"chunk-{i}" for i in range(len(chunks))],
    documents=chunks,
    metadatas=[{"source": source} for source in sources]
)
print("записей в коллекции:", collection.count())

results = collection.query(query_texts=["Как поменять структуру таблиц после изменения моделей?"], n_results=2)
for chunk_id, distance, metadata in zip(results["ids"][0], results["distances"][0], results["metadatas"][0]):
    print(f"{chunk_id}  расстояние {distance:.3f}  источник {metadata['source']}")

results = collection.query(query_texts=["Что делать перед релизом?"], n_results=1, where={"source": "deploy"})
print(results["documents"][0][0])
