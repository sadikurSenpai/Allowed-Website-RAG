from src.ingest.scrape import scrape_allowed_sites
from src.ingest.chunk import chunk_docs
from src.ingest.embed import embed_and_save

docs = scrape_allowed_sites()
chunks = chunk_docs(docs)
embed_and_save(chunks)
print(f"Indexed {len(chunks)} chunks from allowed sites.")