from threading import Lock

# Stores uploaded documents
documents = {}

# Stores conversation sessions
sessions = {}

lock = Lock()
