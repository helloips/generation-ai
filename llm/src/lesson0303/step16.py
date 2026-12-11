# https://stepik.org/lesson/2077915/step/16?unit=2107841
from chromadb import Collection


def index_document(
    collection: Collection,
    doc_id: str,
    chunks: list[str],
    source: str
) -> int:
    # Delete old fragments of this document
    collection.delete(where={"doc_id": doc_id})

    # If no chunks, return 0
    if not chunks:
        return 0

    # Prepare data for upsert
    ids = [f"{doc_id}:{i}" for i in range(len(chunks))]
    metadatas = [
        {"doc_id": doc_id, "source": source, "position": i}
        for i in range(len(chunks))
    ]

    # Write all fragments at once
    collection.upsert(ids=ids, documents=chunks, metadatas=metadatas)

    return len(chunks)
