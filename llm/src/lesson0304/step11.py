# https://stepik.org/lesson/2077916/step/11?unit=2107842

import uuid

VECTOR_SIZE = 1536


def make_points(chunks: list[dict]) -> list[dict]:
    points = []

    for chunk in chunks:
        chunk_id = chunk['chunk_id']
        vector = chunk['vector']

        # Check vector length
        if len(vector) != VECTOR_SIZE:
            raise ValueError(chunk_id)

        # Generate deterministic UUID from chunk_id
        point_id = str(uuid.uuid5(uuid.NAMESPACE_URL, chunk_id))

        points.append({
            "id": point_id,
            "vector": vector,
            "payload": {
                "chunk_id": chunk_id,
                "doc_id": chunk['doc_id'],
                "text": chunk['text']
            }
        })

    return points
