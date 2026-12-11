# https://stepik.org/lesson/2077916/step/12?unit=2107842


def build_filter(team: str, sources: list[str], include_archived: bool) -> dict:
    must = [{"key": "team", "match": {"value": team}}]

    # Add source filter if sources is not empty
    if sources:
        must.append({"key": "source", "match": {"any": list(sources)}})

    result = {"must": must}

    # Add must_not for archived documents if not including archived
    if not include_archived:
        result["must_not"] = [{"key": "archived", "match": {"value": True}}]

    return result
