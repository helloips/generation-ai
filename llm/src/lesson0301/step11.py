# https://stepik.org/lesson/2077803/step/11?unit=2107728

import math


def rank_fragments(
    query: list[float],
    fragments: dict[str, list[float]],
    k: int
) -> list[tuple[str, float]]:
    query_len = len(query)

    # Validate vector lengths
    for frag_id, vector in fragments.items():
        if len(vector) != query_len:
            raise ValueError(frag_id)

    # Calculate query norm once
    query_norm = math.sqrt(sum(x * x for x in query))

    # Calculate cosine similarity for each fragment
    similarities = []
    for frag_id, vector in fragments.items():
        # Dot product
        dot_product = sum(q * v for q, v in zip(query, vector))

        # Fragment norm
        frag_norm = math.sqrt(sum(x * x for x in vector))

        # Cosine similarity (0.0 if either norm is zero)
        if query_norm == 0 or frag_norm == 0:
            similarity = 0.0
        else:
            similarity = dot_product / (query_norm * frag_norm)

        # Round to 3 decimal places
        similarity = round(similarity, 3)

        similarities.append((frag_id, similarity))

    # Sort by similarity descending, preserving original order for equal values
    # Python's sort is stable, so we just sort by similarity in reverse
    similarities.sort(key=lambda x: x[1], reverse=True)

    # Return top k (or all if fewer than k)
    return similarities[:k]
