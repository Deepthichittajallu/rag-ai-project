from fastapi import APIRouter, HTTPException
from app.sessions import get_history
from fastapi import APIRouter, HTTPException
from fastapi.responses import Response
from app.storage import sessions
from app.utils.pdf_export import generate_session_pdf

router = APIRouter()

@router.get("/session/{session_id}")
def get_session(session_id: str):
    history = get_history(session_id)

    if history is None:
        raise HTTPException(status_code=404, detail="Session not found")

    return {
        "session_id": session_id,
        "history": history
    }



@router.get("/session/{session_id}/export")
def export_session(session_id: str):
    if session_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")

    pdf_bytes = generate_session_pdf(
        session_id=session_id,
        history=sessions[session_id]
    )

    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={
            "Content-Disposition": f'attachment; filename="session_{session_id}.pdf"'
        }
    )