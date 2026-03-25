import fitz  # PyMuPDF
import os
from typing import List, Iterator
from backend.embedder import embed_texts
from backend.db import db
from backend.config import CHUNK_SIZE, CHUNK_OVERLAP

def chunk_text(text: str, chunk_size: int, overlap: int) -> List[str]:
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - overlap
    return chunks

def ingest_pdf(pdf_path: str) -> None:
    doc = fitz.open(pdf_path)
    all_chunks = []
    for page_num in range(len(doc)):
        page = doc[page_num]
        text = page.get_text()
        chunks = chunk_text(text, CHUNK_SIZE, CHUNK_OVERLAP)
        for i, chunk in enumerate(chunks):
            all_chunks.append({
                "filename": os.path.basename(pdf_path),
                "page_num": page_num + 1,
                "chunk_index": i,
                "content": chunk
            })
    doc.close()

    # Embed
    contents = [c["content"] for c in all_chunks]
    embeddings = embed_texts(contents)
    for chunk, emb in zip(all_chunks, embeddings):
        chunk["embedding"] = emb

    # Store
    db.insert_documents(all_chunks)
