from typing import List, Dict, Any
import os
from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.config import Settings

CHROMA_DIR = os.getenv('CHROMA_DIR', './chroma_db')
EMBED_MODEL = os.getenv('EMBED_MODEL', 'sentence-transformers/all-MiniLM-L6-v2')

class RagSystem:
    def __init__(self):
        # persistent local chroma
        self.client = chromadb.Client(Settings(chroma_db_impl="chromadb.db.impl.SQLiteDB", persist_directory=CHROMA_DIR))
        self.collection = None
        self._init_collection()

        # load embedding model
        self.embedder = SentenceTransformer(EMBED_MODEL)

    def _init_collection(self):
        try:
            self.collection = self.client.get_collection(name='clinical_notes')
        except Exception:
            self.collection = self.client.create_collection(name='clinical_notes')

    def ingest_documents(self, docs: List[Dict[str, Any]]):
        # docs: [{'id': '1', 'text': '...', 'meta': {...}}]
        ids = [d['id'] for d in docs]
        texts = [d['text'] for d in docs]
        metas = [d.get('meta', {}) for d in docs]
        embeddings = self.embedder.encode(texts, convert_to_numpy=True).tolist()
        self.collection.add(ids=ids, metadatas=metas, documents=texts, embeddings=embeddings)
        self.client.persist()
        return len(ids)

    def query(self, q: str, top_k: int = 5):
        emb = self.embedder.encode([q], convert_to_numpy=True).tolist()[0]
        results = self.collection.query(query_embeddings=[emb], n_results=top_k)
        hits = []
        for i, id_ in enumerate(results['ids'][0]):
            hits.append({'id': id_, 'score': results['distances'][0][i], 'metadata': results['metadatas'][0][i], 'document': results['documents'][0][i]})
        return hits