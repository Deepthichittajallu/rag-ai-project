from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.storage import documents
from app.sessions import get_or_create_session, add_message
from app.batching import retrieve_relevant_chunks
from app.gemini_client import ask_gemini

router = APIRouter()

class AskRequest(BaseModel):
    session_id: str | None = None
    document_ids: list[str]
    question: str

@router.post("/ask")
def ask_question(req: AskRequest):
    all_chunks = []

    for doc_id in req.document_ids:
        if doc_id not in documents:
            raise HTTPException(status_code=404, detail="Document not found")

        if documents[doc_id]["status"] != "completed":
            raise HTTPException(status_code=400, detail="Document not processed")

        all_chunks.extend(documents[doc_id]["chunks"])

    relevant_chunks = retrieve_relevant_chunks(all_chunks, req.question)

    if not relevant_chunks:
        relevant_chunks = all_chunks[:1]

    answer, tokens_used = ask_gemini(req.question, relevant_chunks)

    session_id = get_or_create_session(req.session_id)

    add_message(session_id, "user", req.question)
    add_message(session_id, "assistant", answer)

    return {
        "answer": answer,
        "session_id": session_id,
        "source_chunks": [
            {
                "document_id": req.document_ids[0],
                "chunk_id": c["chunk_id"],
                "text": c["text"]
            }
            for c in relevant_chunks
        ],
        "batch_size": len(relevant_chunks),
        "tokens_used": tokens_used
    }
