from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_upload_txt():
    files = {
        "file": ("test.txt", b"Hello document QA", "text/plain")
    }
    res = client.post("/upload", files=files)
    assert res.status_code == 202
    assert "document_id" in res.json()
