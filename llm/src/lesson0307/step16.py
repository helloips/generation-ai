# https://stepik.org/lesson/2077919/step/16?unit=2107845


def recall_at_k(retrieved: list[str], relevant: set[str], k: int) -> float:
    if not relevant:
        return 0.0

    # Take first k retrieved, convert to set to handle duplicates
    top_k = set(retrieved[:k])

    # Count how many relevant IDs are in top_k
    found = len(relevant & top_k)

    return found / len(relevant)
