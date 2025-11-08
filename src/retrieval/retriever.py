# retrieval/retriever.py
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from urllib.parse import urlparse
import os

EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")

class RestrictedRetriever:
    def __init__(self):
        # Make sure to instantiate the same type of embeddings used when building the index.
        self.embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
        self.vectorstore = FAISS.load_local(
            "vector_db", self.embeddings, allow_dangerous_deserialization=True
        )
        self.allowed = self._load_allowed()

    def _load_allowed(self):
        with open("data/allowed_sites.txt") as f:
            return {urlparse(l.strip()).netloc for l in f if l.strip()}

    def retrieve(self, query: str, k: int = 5):
        # Fetch **10×** candidates instead of 3×
        candidates = self.vectorstore.similarity_search_with_score(query, k=k*10)
        filtered = []
        for doc, _ in candidates:
            src = doc.metadata.get("source", "")
            domain = urlparse(src).netloc
            if domain in self.allowed:
                filtered.append(doc)
                if len(filtered) >= k:
                    break
        return filtered[:k]
