# https://stepik.org/lesson/2077919/step/15?unit=2107845

EMBEDDING_SIZES = {
    "text-embedding-ada-002": 1536,
    "text-embedding-3-small": 1536,
    "text-embedding-3-large": 3072,
}


class SearchConfig:
    def __init__(
        self,
        embedding_model: str,
        vector_size: int,
        chunk_size: int,
        chunk_overlap: int,
        use_reranker: bool,
        candidates: int,
        top_n: int
    ):
        self.embedding_model = embedding_model
        self.vector_size = vector_size
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.use_reranker = use_reranker
        self.candidates = candidates
        self.top_n = top_n

    def problems(self) -> list[str]:
        result = []

        # Check embedding model and vector size
        if self.embedding_model not in EMBEDDING_SIZES:
            result.append("unknown_model")
        elif self.vector_size != EMBEDDING_SIZES[self.embedding_model]:
            result.append("vector_size_mismatch")

        # Check overlap
        if self.chunk_overlap >= self.chunk_size:
            result.append("overlap_too_large")

        # Check top_n
        if self.top_n < 1:
            result.append("top_n_too_small")

        # Check candidates (only if reranker is enabled)
        if self.use_reranker and self.candidates < self.top_n:
            result.append("too_few_candidates")

        return result
