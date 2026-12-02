# Telecom Knowledge Assistant — Offline RAG Demo

A small, runnable project that demonstrates the **retrieval** stage of Retrieval-Augmented Generation (RAG) using telecom knowledge documents. It includes a FastAPI backend, a simple web UI, document upload, chunking, lightweight lexical/TF-IDF-style retrieval, and source references.

> Honest scope: This demo does not use an LLM, embeddings, or a vector database. It retrieves relevant document chunks and shows them with source filenames. This keeps it easy to run locally without API keys or model downloads. It is a learning prototype, not a production telecom tool.

## Requirements
- Windows 10/11
- Python 3.10 or newer
- Internet connection for the first installation of Python packages

## Quick start (Windows)
1. Extract the ZIP.
2. Open the extracted folder.
3. Double-click **run.bat**. It creates a virtual environment, installs dependencies, and starts the app.
4. Open your browser to **http://127.0.0.1:8000**.
5. Ask a question, for example: `What steps should I follow for intermittent broadband connectivity?`
6. Stop the server using `Ctrl+C` in the terminal.

If Windows blocks the batch file, open PowerShell in the project folder and run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\run.ps1
```

## Included knowledge documents
- `docs/telecom_basics.md`
- `docs/troubleshooting_playbook.md`
- `docs/rag_concepts.md`

## Add documents
Use the web interface to upload UTF-8 `.txt` or `.md` files. Or place them in the `data` folder. Uploaded documents are retained in `data` and searchable on the next query.

## API endpoints
- `GET /api/health` — health and loaded-chunk count
- `POST /api/query` — JSON `{ "question": "..." }`
- `POST /api/upload` — multipart file upload (`.txt` or `.md`)
- `GET /docs` — interactive FastAPI Swagger API documentation

## Run basic tests
After dependencies are installed:
```powershell
python tests.py
```

## Architecture
```text
Knowledge documents (.md/.txt)
        ↓
Document loader
        ↓
Chunking (size + overlap)
        ↓
Lexical scoring / retrieval
        ↓
Top relevant chunks
        ↓
Web UI displays excerpts + source filenames
```

## Suggested future enhancements
1. Replace lexical retrieval with embeddings and a vector database.
2. Add an approved LLM generation step with prompt grounding and citations.
3. Add PDF ingestion and metadata filtering.
4. Add evaluation datasets, retrieval precision checks, logging, authentication, and access controls before any real deployment.

## Privacy
Use synthetic, public, or explicitly approved documents only. Do not upload customer PII, passwords, internal confidential documents, or production data to this demo unless authorized.
