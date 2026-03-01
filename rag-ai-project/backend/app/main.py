from fastapi import FastAPI
from app.routes.upload import router as upload_router
from app.routes.documents import router as documents_router
from app.routes.ask import router as ask_router
from app.routes.sessions import router as sessions_router

app = FastAPI(title="Document QA API")

@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(upload_router)
app.include_router(documents_router)
app.include_router(ask_router)
app.include_router(sessions_router)