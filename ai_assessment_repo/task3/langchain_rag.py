# LangChain wrapper around the existing Chroma RAG implementation.
# Provides a simple RetrievalQA chain using sentence-transformers and Chromadb.
from typing import List, Dict, Any
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import Chroma
from langchain.chains import RetrievalQA
from langchain.llms import HuggingFaceHub
import os

CHROMA_DIR = os.getenv('CHROMA_DIR', './chroma_db')
EMBED_MODEL = os.getenv('EMBED_MODEL', 'sentence-transformers/all-MiniLM-L6-v2')
SUMMARIZER_MODEL = os.getenv('SUMMARIZER_MODEL', 'google/flan-t5-small')

class LangChainRag:
    def __init__(self):
        # Use HuggingFaceEmbeddings (wraps sentence-transformers)
        self.embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)
        self.db = Chroma(persist_directory=CHROMA_DIR, embedding_function=self.embeddings)
        # LLM: use HuggingFaceHub or local HF model; user can switch to OpenAI by setting env vars and swapping
        self.llm = HuggingFaceHub(repo_id=SUMMARIZER_MODEL)  # lightweight; swap as needed
        self.chain = RetrievalQA.from_chain_type(llm=self.llm, chain_type="stuff", retriever=self.db.as_retriever())

    def answer(self, question: str, top_k: int = 5) -> Dict[str, Any]:
        res = self.chain({"query": question})
        # res contains 'result' and optionally source_documents depending on chain
        return {"question": question, "answer": res.get('result')}