from fastapi import APIRouter, HTTPException
from app.storage import documents

router = APIRouter()

@router.get("/documents/{document_id}/status")
def document_status(document_id: str):
    if document_id not in documents:
        raise HTTPException(status_code=404, detail="Document not found")

    return {
        "document_id": document_id,
        "status": documents[document_id]["status"]
    }

@router.get("/documents/{document_id}/chunks")
def document_chunks(document_id: str):
    if document_id not in documents:
        raise HTTPException(status_code=404, detail="Document not found")

    return {
        "document_id": document_id,
        "chunks": documents[document_id]["chunks"]
    }
