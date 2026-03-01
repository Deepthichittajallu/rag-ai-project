from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_ask_mock():
    payload = {
        "document_ids": [],
        "question": "What is this?"
    }

    res = client.post("/ask", json=payload)
    assert res.status_code == 200
    assert "answer" in res.json()
    assert "batch_size" in res.json()
