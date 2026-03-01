import uuid
from app.storage import sessions, lock

def get_or_create_session(session_id: str | None):
    with lock:
        if session_id and session_id in sessions:
            return session_id

        new_id = session_id or str(uuid.uuid4())
        sessions[new_id] = []
        return new_id

def add_message(session_id: str, role: str, message: str):
    sessions[session_id].append({
        "role": role,
        "message": message
    })

def get_history(session_id: str):
    return sessions.get(session_id, [])