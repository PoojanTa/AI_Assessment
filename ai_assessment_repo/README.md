
# AI Developer Assessment — Handwritten Notes Digitization, Summarization, RAG, and Cloud Deployment

This repository contains a complete, modular solution for the assessment:
- Task 1: Handwritten Notes Digitization & Indexing
- Task 2: Clinical Record Summarization with an LLM
- Task 3: Mini RAG Agent (vector DB + retrieval)
- Task 4: Cloud-Native Deployment (Docker + Cloud Run guidance)

**Contents**
- `task1/` OCR ingestion & cleaning (pytesseract / easyocr fallback)
- `task2/` Summarization (Hugging Face or OpenAI support) -> structured JSON
- `task3/` RAG pipeline using Chroma (local) + sentence-transformers embeddings via HuggingFace
- `api/` FastAPI microservice exposing endpoints for OCR, summarize, and RAG queries
- `samples/` synthetic handwritten images (3 PNGs) and example JSON outputs
- `docker/` Dockerfile + cloudbuild.yaml for GCP Cloud Run deployment
- `scripts/` helper scripts (db init, ingest, run locally)
- `requirements.txt` - packages used
- `README.md` - this file
- `LICENSE` - MIT

**Design decisions (high level)**
- Free-first approach: primary OCR using `pytesseract` (Tesseract is open-source). Optional connector templates for AWS Textract and GCP Document AI included.
- LLM usage: support for both `transformers` (local HF models) and `OpenAI` via env var. Candidate can choose free/local models or their API key.
- Vector DB: use `chromadb` (local, easy to run) or FAISS. Chroma chosen for simpler local usage and HTTP-free operation.
- Modular: each task is a Python package under `task1`, `task2`, `task3` to allow unit testing and reuse.
- Cloud deployment: Dockerfile and `cloudbuild.yaml` for GCP Cloud Run. Also instructions to deploy to Cloud Run and alternative: local Docker run.
- Security: secrets passed via environment variables in Docker/Cloud Run.

**How to run (local quickstart)**
1. Create a Python virtualenv and install requirements:
   ```bash
   python -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Install Tesseract engine on your machine (required for `pytesseract`):
   - macOS: `brew install tesseract`
   - Ubuntu: `sudo apt-get install -y tesseract-ocr`
3. Run the FastAPI app locally:
   ```bash
   uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
   ```
4. Try sample endpoints:
   - `POST /ocr/ingest` with sample image file(s)
   - `POST /summarize/batch` to generate structured JSON outputs
   - `GET /rag/query?q=diabetes` for RAG retrievals

**Deliverables included**
- Sample images (`samples/handwritten_1.png`, ...)
- Example JSON outputs in `samples/outputs/`
- `ai_assessment_repo.zip` (this archive) — ready to upload to GitHub

---
See directory-specific README sections for development notes and API specs.


## Updates
- Added 7 synthetic handwritten notes to bring total to 10 samples.
- Added a LangChain wrapper `task3/langchain_rag.py` providing a RetrievalQA chain using Chroma and HuggingFace embeddings.
- Updated `scripts/ingest_samples.py` to ingest all sample images into Chroma.
