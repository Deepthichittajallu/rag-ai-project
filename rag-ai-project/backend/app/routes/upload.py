import uuid
from fastapi import APIRouter, UploadFile, File, HTTPException, BackgroundTasks
from app.storage import documents, lock
from app.document_parser import parse_pdf, parse_txt, parse_docx
from app.chunker import chunk_text

router = APIRouter()

ALLOWED_EXTENSIONS = {".pdf", ".txt", ".docx"}

def process_document(document_id: str, filename: str, file_bytes: bytes):
    try:
        if filename.endswith(".pdf"):
            text = parse_pdf(file_bytes)
        elif filename.endswith(".txt"):
            text = parse_txt(file_bytes)
        elif filename.endswith(".docx"):
            text = parse_docx(file_bytes)
        else:
            raise ValueError("Unsupported type")

        chunks = chunk_text(text)

        with lock:
            documents[document_id]["chunks"] = chunks
            documents[document_id]["status"] = "completed"

    except Exception:
        with lock:
            documents[document_id]["status"] = "failed"

@router.post("/upload", status_code=202)
async def upload_document(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...)
):
    filename = file.filename.lower()

    if not any(filename.endswith(ext) for ext in ALLOWED_EXTENSIONS):
        raise HTTPException(status_code=400, detail="Unsupported file type")

    document_id = str(uuid.uuid4())
    file_bytes = await file.read()

    with lock:
        documents[document_id] = {
            "id": document_id,
            "filename": file.filename,
            "status": "processing",
            "chunks": []
        }

    background_tasks.add_task(
        process_document,
        document_id,
        filename,
        file_bytes
    )

    return {
        "document_id": document_id,
        "filename": file.filename,
        "message": "Document accepted for processing."
    }
