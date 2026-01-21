def decompose_query(question: str) -> list[str]:
    """
    Rule-based query decomposition.
    Simple, reliable, no extra LLM dependency.
    """

    question = question.lower()

    sub_questions = []

    if "and" in question:
        parts = question.split(" and ")
        sub_questions.extend([p.strip().capitalize() + "?" for p in parts])
    else:
        sub_questions.append(question.capitalize())

    return sub_questions
