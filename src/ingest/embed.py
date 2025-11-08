# src/ingest/embed.py
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
import pickle
from langchain_core.documents import Document
from dotenv import load_dotenv
import os

load_dotenv()

# name you asked for
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")

def embed_and_save(chunks: list[Document]):
    # Use the HuggingFace embeddings wrapper.
    # Some wrappers accept the HF model path like "sentence-transformers/all-MiniLM-L6-v2".
    # If you encounter errors, try prefixing with "sentence-transformers/".
    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

    # ---- 1. Guarantee every chunk has a source ----
    for doc in chunks:
        if "source" not in doc.metadata:
            # fallback – use the first URL from allowed_sites.txt
            with open("data/allowed_sites.txt") as f:
                first_url = next((l.strip() for l in f if l.strip()), "")
            doc.metadata["source"] = first_url

    # ---- 2. Build FAISS from *texts* + *metadatas* ----
    texts     = [doc.page_content for doc in chunks]
    metadatas = [doc.metadata for doc in chunks]

    vectorstore = FAISS.from_texts(
        texts=texts,
        embedding=embeddings,
        metadatas=metadatas,
    )

    vectorstore.save_local("vector_db")
    print(f"Indexed {len(chunks)} chunks (source = {metadatas[0].get('source')})")
