from typing import List, Dict
from backend.embedder import embed_texts
from backend.db import db

def retrieve(query: str, top_k: int = 5) -> List[Dict]:
    query_emb = embed_texts([query])[0]
    results = db.similarity_search(query_emb, top_k)
    return results
