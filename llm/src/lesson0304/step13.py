# https://stepik.org/lesson/2077916/step/13?unit=2107842

from typing import Protocol


class SourceCollection(Protocol):
    def delete_where(self, where: dict) -> None: ...


def delete_source(store: SourceCollection, team: str, source: str) -> None:
    store.delete_where({"team": team, "source": source})
