from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import JSONResponse
from typing import List
import uvicorn
from task1.ocr import ocr_image
from task2.summarizer import summarize_text_batch
from task3.rag import RagSystem

app = FastAPI(title="AI Assessment API")

# Initialize RAG system (loads DB from local directory or creates new)
rag = RagSystem()

@app.post("/ocr/ingest")
async def ingest(files: List[UploadFile] = File(...)):
    results = []
    for f in files:
        content = await f.read()
        text = ocr_image(content)
        results.append({"filename": f.filename, "text": text})
    return JSONResponse(results)

@app.post("/summarize/batch")
async def summarize_batch(items: List[dict]):
    # items: list of {"filename": "...", "text": "..."}
    outputs = summarize_text_batch(items)
    return JSONResponse(outputs)

@app.post("/rag/ingest_from_json")
async def rag_ingest(json_items: List[dict]):
    # json_items: list of {"id": "...", "text": "...", "meta": {...}}
    ingested = rag.ingest_documents(json_items)
    return {"status": "ok", "ingested": ingested}

@app.get("/rag/query")
def rag_query(q: str, top_k: int = 5):
    hits = rag.query(q, top_k=top_k)
    return {"query": q, "results": hits}

if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8000)