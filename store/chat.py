import google.generativeai as genai
from typing import List
from backend.config import GEMINI_API_KEY
from .retrieval import retrieve

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

def generate_response(query: str) -> str:
    contexts = retrieve(query)
    context_text = "\n\n".join([ctx["content"] for ctx in contexts])
    
    prompt = f"""Use the following context to answer the query. If context is irrelevant, say so.

Context:
{context_text}

Query: {query}

Answer:"""
    
    response = model.generate_content(prompt)
    return response.text
