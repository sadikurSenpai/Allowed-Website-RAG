# ingest/scrape.py
from langchain_community.document_loaders import RecursiveUrlLoader, SitemapLoader
from bs4 import BeautifulSoup
import os

def scrape_allowed_sites():
    with open("data/allowed_sites.txt") as f:
        urls = [line.strip() for line in f if line.strip()]

    docs = []
    for url in urls:
        try:
            loader = RecursiveUrlLoader(url, max_depth=1, timeout=30)   # shallow crawl
            raw_docs = loader.load()

            # ---- attach source URL to every page ----
            for d in raw_docs:
                d.metadata["source"] = url   # <-- crucial line
            docs.extend(raw_docs)
        except Exception as e:
            print(f"[FAIL] {url} → {e}")
    return docs