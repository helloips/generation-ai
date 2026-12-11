# https://stepik.org/lesson/2077917/step/18?unit=2107843

from typing import Protocol


class ChunkStore(Protocol):
    def neighbors(self, source: str, section: str, position: int) -> list[dict]: ...


def expand_neighbors(store: ChunkStore, hits: list[dict]) -> list[dict]:
    if not hits:
        return []

    result = []
    seen_ids = set()

    for hit in hits:
        # Add hit if not already seen
        if hit["id"] not in seen_ids:
            result.append({
                "id": hit["id"],
                "source": hit["source"],
                "section": hit["section"],
                "position": hit["position"]
            })
            seen_ids.add(hit["id"])

        # Get neighbors
        neighbors = store.neighbors(hit["source"], hit["section"], hit["position"])

        for neighbor in neighbors:
            # Skip if already seen
            if neighbor["id"] in seen_ids:
                continue

            # Check same source and section
            if neighbor["source"] != hit["source"] or neighbor["section"] != hit["section"]:
                continue

            # Check position differs by exactly 1
            if abs(neighbor["position"] - hit["position"]) != 1:
                continue

            result.append({
                "id": neighbor["id"],
                "source": neighbor["source"],
                "section": neighbor["section"],
                "position": neighbor["position"]
            })
            seen_ids.add(neighbor["id"])

    return result
