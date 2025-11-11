# How to evaluate this submission (for recruiters)

- Run the FastAPI app and try the 3 sample images in `samples/`.
- Look at modular code under `task1`, `task2`, `task3` for clear separation:
  - `task1/ocr.py` for OCR ingestion and cleaning.
  - `task2/summarizer.py` for LLM-based summarization templates.
  - `task3/rag.py` for vector ingestion and querying with Chroma.
- Deployment: check `docker/` for Dockerfile and `cloudbuild.yaml` for Cloud Run CI-friendly deployment.
- The code is intentionally template-oriented to allow swapping in managed services (Textract/DocumentAI/OpenAI) with minimal changes.