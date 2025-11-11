---
## API Endpoints (examples)

### 1) OCR ingest
`POST /ocr/ingest` - multipart form. Receives files. Returns extracted text.
Example (curl):
```
curl -X POST -F 'files=@samples/handwritten_1.png' http://localhost:8000/ocr/ingest
```

### 2) Summarize batch
`POST /summarize/batch` - JSON array body: [{ "filename": "...", "text": "..." }, ...]

### 3) RAG ingest
`POST /rag/ingest_from_json` - JSON array body: [{ "id":"...", "text":"...", "meta":{...} }, ...]

### 4) RAG query
`GET /rag/query?q=diabetes&top_k=5`