# ingest/chunk.py
from langchain_text_splitters  import RecursiveCharacterTextSplitter

def chunk_docs(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=256,     
        chunk_overlap=25,
        separators=["\n\n", "\n", " ", ""]
    )
    return splitter.split_documents(docs)