# Developer Notes & Advanced Options

- **OCR Improvements**: add preprocessing (binarization, dilation, noise removal) in `task1/ocr.py` to improve handwriting accuracy. Use OpenCV for advanced image ops.
- **Better LLM JSON enforcement**: use OpenAI function-calling, or use a tool like `schema-guided` prompting and parse with `jsonschema` to validate. See `task2/summarizer.py` comments.
- **Scale vector DB**: swap chromadb to FAISS or managed Pinecone for production. Chroma supports SQLite persistence for quick demos.
- **Search API**: add Elasticsearch or PGFullText for keyword search over structured fields.
- **Deployment**: for Cloud Run set concurrency to 1 for CPU-bound embedding operations, or use separate embedder worker and async tasks via Cloud Tasks.