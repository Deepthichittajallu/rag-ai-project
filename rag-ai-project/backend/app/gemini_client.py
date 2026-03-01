from app.config import GEMINI_API_KEY, USE_REAL_GEMINI


def ask_gemini(question: str, chunks: list):
    """
    Returns:
        (answer: str, tokens_used: int)
    """

    # MOCK MODE (DEFAULT & SAFE)
    if not USE_REAL_GEMINI:
        return (
            "This is a mock answer. Gemini integration is disabled.",
            0,
        )

    # REAL GEMINI MODE
    if not GEMINI_API_KEY:
        raise RuntimeError("GEMINI_API_KEY is not set")

    from google import genai

    client = genai.Client(api_key=GEMINI_API_KEY)

    # Extract text safely
    texts: list[str] = []
    for chunk in chunks[:5]:
        if isinstance(chunk, dict) and "text" in chunk:
            texts.append(chunk["text"])
        elif isinstance(chunk, str):
            texts.append(chunk)

    context = "\n\n".join(texts)

    prompt = f"""
You are a helpful document question-answering assistant.

Context:
{context}

Question:
{question}

Answer clearly and concisely.
"""

    try:
        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=[prompt],
        )

        answer = response.text or "No response generated"
        tokens_used = (
            response.usage_metadata.total_token_count
            if response.usage_metadata
            else 0
        )

        return answer, tokens_used

    except Exception as e:
        raise RuntimeError(f"Gemini API error: {str(e)}")
