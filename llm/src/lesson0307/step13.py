# https://stepik.org/lesson/2077919/step/13?unit=2107845


def window_chunks(text: str, chunk_size: int, overlap: int) -> list[str]:
    if overlap >= chunk_size:
        raise ValueError("overlap must be less than chunk_size")

    if not text:
        return []

    step = chunk_size - overlap
    result = []
    start = 0

    while start < len(text):
        window = text[start:start + chunk_size]
        result.append(window)

        # Stop if window reached the end of text
        if start + chunk_size >= len(text):
            break

        start += step

    return result
