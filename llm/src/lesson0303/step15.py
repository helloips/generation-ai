# https://stepik.org/lesson/2077915/step/15?unit=2107841


def select_fragments(results: dict, max_distance: float) -> list[dict]:
    # Get the first (and only) query results
    ids = results['ids'][0]
    documents = results['documents'][0]
    metadatas = results['metadatas'][0]
    distances = results['distances'][0]

    fragments = []
    for i, distance in enumerate(distances):
        if distance <= max_distance:
            # Get source from metadata, handling None metadata or missing source
            metadata = metadatas[i]
            if metadata is not None and 'source' in metadata:
                source = metadata['source']
            else:
                source = None

            fragments.append({
                "id": ids[i],
                "text": documents[i],
                "source": source
            })

    return fragments
