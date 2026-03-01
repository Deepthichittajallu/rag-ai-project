def retrieve_relevant_chunks(all_chunks: list, question: str, max_chunks: int = 3):
    keywords = question.lower().split()
    scored = []

    for chunk in all_chunks:
        score = sum(1 for k in keywords if k in chunk["text"].lower())
        if score > 0:
            scored.append((score, chunk))

    scored.sort(reverse=True, key=lambda x: x[0])

    return [c for _, c in scored[:max_chunks]]
