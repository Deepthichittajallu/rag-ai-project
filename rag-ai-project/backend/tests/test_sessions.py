from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_session_lifecycle():
    res = client.post("/ask", json={
        "document_ids": [],
        "question": "Hello"
    })
    session_id = res.json()["session_id"]

    history = client.get(f"/session/{session_id}")
    assert history.status_code == 200
    assert len(history.json()["history"]) >= 2
