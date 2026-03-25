from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List
from backend.config import EMBEDDING_MODEL

model = SentenceTransformer(EMBEDDING_MODEL)

def embed_texts(texts: List[str]) -> List[List[float]]:
    embeddings = model.encode(texts)
    return embeddings.tolist()
