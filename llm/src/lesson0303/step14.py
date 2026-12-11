# https://stepik.org/lesson/2077915/step/14?unit=2107841
import re


def split_chunks(text: str) -> list[str]:
    # Replace Windows line endings with Unix line endings
    text = text.replace('\r\n', '\n')

    # Split by one or more empty lines (lines with only spaces/tabs or completely empty)
    # Empty line pattern: a line that has only whitespace (spaces/tabs) or nothing
    chunks = re.split(r'\n(?:[ \t]*\n)+', text)

    # Strip whitespace from edges and filter out empty chunks
    result = []
    for chunk in chunks:
        stripped = chunk.strip()
        if stripped:
            result.append(stripped)

    return result
