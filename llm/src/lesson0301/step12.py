# https://stepik.org/lesson/2077803/step/12?unit=2107728

from typing import Callable, Protocol


class EmbeddingClient(Protocol):
    def embed(
        self, *, model: str, input: list[str], truncate: bool
    ) -> dict:
        ...


def embed_batched(
    client: EmbeddingClient,
    texts: list[str],
    model: str,
    max_batch_tokens: int,
    count_tokens: Callable[[str], int]
) -> list[list[float]]:
    if not texts:
        return []

    # Count tokens for each text exactly once, in order
    token_counts = [count_tokens(text) for text in texts]

    # Build batches
    result = []
    batch = []
    batch_tokens = 0

    for i, text in enumerate(texts):
        text_tokens = token_counts[i]

        # Check if adding this text would exceed the limit
        if batch and batch_tokens + text_tokens > max_batch_tokens:
            # Send current batch
            response = client.embed(model=model, input=batch, truncate=False)
            result.extend(response["embeddings"])
            # Start new batch
            batch = []
            batch_tokens = 0

        batch.append(text)
        batch_tokens += text_tokens

    # Send the last batch if non-empty
    if batch:
        response = client.embed(model=model, input=batch, truncate=False)
        result.extend(response["embeddings"])

    return result
