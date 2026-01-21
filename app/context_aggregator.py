def aggregate_contexts(retrieved_docs: list[list[str]]) -> str:
    """
    Merge retrieved contexts from multiple sub-queries.
    """

    seen = set()
    merged = []

    for docs in retrieved_docs:
        for d in docs:
            if d not in seen:
                merged.append(d)
                seen.add(d)

    return "\n\n".join(merged)
