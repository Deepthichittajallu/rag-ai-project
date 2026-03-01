# Document Question Answering System using Batched Gemini API Calls

## Overview

This project implements a **Document Question Answering (QA) system** using a **Retrieval-Augmented Generation (RAG)** approach with **batched Google Gemini API calls**. Users can upload documents, ask questions about their content, and receive AI-generated answers grounded in the uploaded text, complete with source attribution, conversational memory, token usage reporting, and PDF export functionality.

The application is fully **containerized with Docker**, exposes a **FastAPI backend**, and provides a simple **Streamlit frontend UI**. It is designed to be cost-efficient, modular, and production-oriented.

---

## Features

- Upload and process documents (`.pdf`, `.txt`, `.docx`)
- Asynchronous document parsing and chunking
- Keyword-based retrieval of relevant text chunks
- Batched requests to the Google Gemini API
- Conversation session tracking
- Token usage reporting per Q&A turn
- Export conversation history as a PDF
- Fully containerized with Docker Compose
- Mock Gemini mode for local/testing environments

---

## Tech Stack

**Backend**

- Python 3.11
- FastAPI
- Google Gemini API (`google-genai`)
- PyPDF2, python-docx
- ReportLab (PDF export)
- Pytest

**Frontend**

- Streamlit
- Requests

**Infrastructure**

- Docker
- Docker Compose

---

## Project Structure
```
document-qa-gemini-batched/
├── backend/
│ ├── app/
│ │ ├── main.py
│ │ ├── config.py
│ │ ├── gemini_client.py
│ │ ├── document_parser.py
│ │ ├── chunker.py
│ │ ├── batching.py
│ │ ├── storage.py
│ │ ├── sessions.py
│ │ ├── routes/
│ │ │ ├── health.py
│ │ │ ├── upload.py
│ │ │ ├── documents.py
│ │ │ ├── ask.py
│ │ │ └── sessions.py
│ │ └── utils/
│ │ └── pdf_export.py
│ ├── tests/
│ │ ├── test_health.py
│ │ ├── test_upload.py
│ │ ├── test_ask_mock.py
│ │ └── test_sessions.py
│ ├── Dockerfile
│ └── requirements.txt
├── frontend/
│ ├── app.py
│ ├── Dockerfile
│ └── requirements.txt
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

---

## Environment Variables

### `.env.example`

```
# Google Gemini API Key
GEMINI_API_KEY=your_gemini_api_key_here

# Backend API port
API_PORT=8000

# Frontend UI port
UI_PORT=8501
```

---

## Running the Application

### Prerequisites

- Docker
- Docker Compose

### Start the system

```
docker compose up --build
```

### Services

| Service     | URL                                                      |
| ----------- | -------------------------------------------------------- |
| Backend API | [http://localhost:8000](http://localhost:8000)           |
| API Docs    | [http://localhost:8000/docs](http://localhost:8000/docs) |
| Frontend UI | [http://localhost:8501](http://localhost:8501)           |

---

## API Endpoints

### Health Check

```
GET /health
```

### Upload Document

```
POST /upload
```

### Document Status

```
GET /documents/{document_id}/status
```

### Document Chunks

```
GET /documents/{document_id}/chunks
```

### Ask Question (Batched Gemini)

```
POST /ask
```

### Get Session History

```
GET /session/{session_id}
```

### Export Session as PDF

```
GET /session/{session_id}/export
```

---

## Gemini Integration Strategy

The system supports **dual-mode Gemini usage**:

- **Real Gemini API** (production)
- **Mock Gemini responses** (local/testing)

Behavior:

- If a valid `GEMINI_API_KEY` is present → real Gemini is used
- If missing or API fails → system gracefully falls back to mock responses

This ensures:

- Zero cost during development
- Stable automated testing
- Production readiness

---

## Testing

All backend tests run inside Docker.

### Run tests

```
docker compose exec api pytest
```

Test coverage includes:

- API health
- Document upload
- Mock Q&A
- Session history

---

## Security

- No secrets are committed
- `.env` is gitignored
- API keys loaded via environment variables only

---

## Author

**Deepthi Chittajallu**

---

## License

This project is submitted for academic evaluation purposes.
