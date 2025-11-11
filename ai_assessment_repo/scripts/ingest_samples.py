#!/usr/bin/env python3
from task1.ocr import ocr_image
from task3.rag import RagSystem
from pathlib import Path
import json

def main():
    rag = RagSystem()
    samples = sorted(Path('samples').glob('handwritten_*.png'))
    docs = []
    for i, p in enumerate(samples, start=1):
        b = p.read_bytes()
        text = ocr_image(b)
        docs.append({'id': f'sample_{i}', 'text': text, 'meta': {'source': str(p.name)}})
    print('Ingesting', len(docs), 'docs to Chroma...')
    rag.ingest_documents(docs)
    print('Done.')

if __name__ == '__main__':
    main()