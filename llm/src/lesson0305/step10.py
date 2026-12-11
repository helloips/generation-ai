# https://stepik.org/lesson/2077917/step/10?unit=2107843


def markdown_chunks(markdown: str, doc_id: str) -> list[dict]:
    lines = markdown.split('\n')

    # Find document title
    title = doc_id
    for line in lines:
        if line.startswith('# '):
            title = line[2:].strip()
            break

    # Parse sections
    sections = []  # list of (header, [lines])
    current_header = ""
    current_lines = []

    for line in lines:
        if line.startswith('# '):
            # Document title line, skip it
            continue
        elif line.startswith('## '):
            # Save previous section if has content
            sections.append((current_header, current_lines))
            # Start new section
            current_header = line[3:].strip()
            current_lines = []
        else:
            # Regular line - add if non-empty after strip
            stripped = line.strip()
            if stripped:
                current_lines.append(stripped)

    # Don't forget the last section
    sections.append((current_header, current_lines))

    # Build chunks
    chunks = []
    chunk_num = 0

    for header, section_lines in sections:
        if not section_lines:
            # Empty section, skip
            continue

        section_text = ' '.join(section_lines)

        if header:
            text = f"{title}. {header}. {section_text}"
        else:
            text = f"{title}. {section_text}"

        chunks.append({
            "id": f"{doc_id}:{chunk_num}",
            "text": text,
            "metadata": {
                "doc_id": doc_id,
                "section": header
            }
        })
        chunk_num += 1

    return chunks
