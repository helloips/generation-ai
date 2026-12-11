# https://stepik.org/lesson/2077919/step/14?unit=2107845


def retrieval_metrics(
    results: dict[str, list[str]],
    expected: dict[str, str],
    k: int
) -> dict:
    if not expected:
        raise ValueError("expected cannot be empty")

    total = len(expected)
    hits = 0
    reciprocal_sum = 0.0

    for question_id, expected_chunk in expected.items():
        # Get search results for this question (empty if not found)
        search_results = results.get(question_id, [])

        # Take first k results
        top_k = search_results[:k]

        # Find rank of expected chunk (1-indexed)
        if expected_chunk in top_k:
            rank = top_k.index(expected_chunk) + 1
            hits += 1
            reciprocal_sum += 1 / rank

    hit_rate = round(hits / total, 3)
    mrr = round(reciprocal_sum / total, 3)

    return {
        "hit_rate": hit_rate,
        "mrr": mrr
    }
