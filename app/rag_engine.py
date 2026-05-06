"""
RAG Engine for Annual Report Analyzer.
Supports pre-loaded data + PDF upload + analysis modes.
"""

from typing import List, Dict, Any, Optional
from data.report_data import REPORT_DOCUMENTS
from chromadb.utils import embedding_functions
import chromadb
import os
import sys
import re
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


COLLECTION_NAME = "annual_report_kb"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
TOP_K = 6
CHUNK_SIZE = 600
CHUNK_OVERLAP = 100


class RAGEngine:
    def __init__(self, persist_directory: str = "./chroma_db"):
        print(" Initialising Annual Report RAG Engine...")
        self.ef = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name=EMBEDDING_MODEL
        )
        self.client = chromadb.PersistentClient(path=persist_directory)
        self.collection = self.client.get_or_create_collection(
            name=COLLECTION_NAME,
            embedding_function=self.ef,
            metadata={"hnsw:space": "cosine"}
        )
        if self.collection.count() == 0:
            print(" Ingesting sample annual report data...")
            self._ingest()
        else:
            print(f"Collection ready with {self.collection.count()} chunks.")

    def _ingest(self):
        ids = [d["id"] for d in REPORT_DOCUMENTS]
        texts = [d["text"] for d in REPORT_DOCUMENTS]
        metadatas = [d["metadata"] for d in REPORT_DOCUMENTS]
        self.collection.add(ids=ids, documents=texts, metadatas=metadatas)
        print(f" Ingested {len(REPORT_DOCUMENTS)} report chunks.")

    def add_documents(self, documents: List[Dict[str, Any]]):
        ids = [d["id"] for d in documents]
        texts = [d["text"] for d in documents]
        metadatas = [d.get("metadata", {}) for d in documents]
        self.collection.add(ids=ids, documents=texts, metadatas=metadatas)

    def chunk_text(self, text: str, doc_id: str,
                   metadata: Optional[Dict] = None) -> List[Dict]:
        text = re.sub(r'\s+', ' ', text).strip()
        chunks, start, idx = [], 0, 0
        while start < len(text):
            end = min(start + CHUNK_SIZE, len(text))
            chunk = text[start:end]
            if chunk.strip():
                chunks.append({
                    "id":       f"{doc_id}_chunk_{idx}",
                    "text":     chunk,
                    "metadata": {**(metadata or {}), "chunk_index": idx,
                                 "source_doc": doc_id}
                })
            start += CHUNK_SIZE - CHUNK_OVERLAP
            idx += 1
        return chunks

    def retrieve(self, query: str, top_k: int = TOP_K,
                 category: Optional[str] = None) -> List[Dict]:
        where = {"category": category} if category else None
        results = self.collection.query(
            query_texts=[query],
            n_results=min(top_k, self.collection.count()),
            where=where
        )
        return [
            {
                "text":     results["documents"][0][i],
                "metadata": results["metadatas"][0][i],
                "distance": results["distances"][0][i],
            }
            for i in range(len(results["documents"][0]))
        ]

    def build_context(self, chunks: List[Dict]) -> str:
        parts = []
        for i, c in enumerate(chunks, 1):
            m = c["metadata"]
            sec = m.get("section", m.get("category", ""))
            parts.append(f"[{i}] [{sec.upper()}]\n{c['text']}")
        return "\n\n".join(parts)

    def stats(self) -> Dict:
        return {
            "total_chunks":    self.collection.count(),
            "collection_name": COLLECTION_NAME,
            "embedding_model": EMBEDDING_MODEL,
        }
