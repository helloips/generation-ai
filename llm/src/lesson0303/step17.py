# https://stepik.org/lesson/2077915/step/17?unit=2107841
from chromadb import Collection


def insert_missing_chunks(collection: Collection, chunks: list[dict]) -> list[str]:
    # If no chunks, return empty list without any calls
    if not chunks:
        return []

    # Get all requested IDs
    requested_ids = [chunk['id'] for chunk in chunks]

    # Check which IDs already exist in the collection
    existing = collection.get(ids=requested_ids, include=[])
    existing_ids = set(existing['ids'])

    # Find missing chunks (preserve order from chunks)
    missing_chunks = [chunk for chunk in chunks if chunk['id'] not in existing_ids]

    # If no missing chunks, return empty list without calling add
    if not missing_chunks:
        return []

    # Prepare data for add
    missing_ids = [chunk['id'] for chunk in missing_chunks]
    documents = [chunk['text'] for chunk in missing_chunks]
    metadatas = [chunk['metadata'] for chunk in missing_chunks]

    # Add missing chunks
    collection.add(ids=missing_ids, documents=documents, metadatas=metadatas)

    return missing_ids
