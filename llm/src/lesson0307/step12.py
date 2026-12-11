# https://stepik.org/lesson/2077919/step/12?unit=2107845
import re


def dedup_chunks(chunks: list[dict]) -> list[dict]:
    # Map normalized text -> index in result
    seen = {}
    result = []

    for chunk in chunks:
        doc_id = chunk["doc_id"]
        text = chunk["text"]

        # Normalize text for comparison
        normalized = text.lower().strip()
        normalized = re.sub(r'\s+', ' ', normalized)

        if normalized not in seen:
            # First occurrence
            entry = {
                "doc_id": doc_id,
                "text": text,
                "also_in": []
            }
            seen[normalized] = len(result)
            result.append(entry)
        else:
            # Duplicate - add to also_in of first occurrence
            first = result[seen[normalized]]
            if doc_id != first["doc_id"] and doc_id not in first["also_in"]:
                first["also_in"].append(doc_id)

    return result
