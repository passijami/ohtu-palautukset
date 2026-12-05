from query_builder import QueryBuilder


def _parse_condition(token):
    parts = token.split()
    if len(parts) == 3 and parts[1] == "=" and parts[0] == "team":
        return ("team", parts[2])
    if len(parts) == 3 and parts[1] == ">=":
        try:
            value = int(parts[2])
        except ValueError as exc:
            raise ValueError(f"invalid value: {parts[2]}") from exc
        return ("at_least", parts[0], value)
    if len(parts) == 3 and parts[1] == "<":
        try:
            value = int(parts[2])
        except ValueError as exc:
            raise ValueError(f"invalid value: {parts[2]}") from exc
        return ("fewer_than", parts[0], value)
    raise ValueError(f"invalid condition: {token}")


def _build_group(group):
    builder = QueryBuilder()
    for token in group.split(" and "):
        token = token.strip()
        if not token:
            raise ValueError("empty condition")
        condition = _parse_condition(token)
        if condition[0] == "team":
            builder = builder.plays_in(condition[1])
        elif condition[0] == "at_least":
            builder = builder.has_at_least(condition[2], condition[1])
        else:
            builder = builder.has_fewer_than(condition[2], condition[1])
    return builder.build()


def parse(query):
    if not isinstance(query, str) or not query.strip():
        raise ValueError("query must be a non-empty string")

    groups = [group.strip() for group in query.split(" or ")]
    if any(not group for group in groups):
        raise ValueError("empty condition group")

    matchers = [_build_group(group) for group in groups]
    if len(matchers) == 1:
        return matchers[0]

    return QueryBuilder().one_of(*matchers).build()
