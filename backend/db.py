import psycopg
from psycopg import Connection
from typing import List, Optional
from backend.config import DB_URL

class PGVectorDB:
    def __init__(self):
        self.conn: Optional[Connection] = None

    def connect(self):
        if not self.conn or self.conn.closed:
            self.conn = psycopg.connect(DB_URL)

    def insert_documents(self, docs: List[dict]):
        """
        docs: [{"filename": str, "page_num": int, "chunk_index": int, "content": str, "embedding": list[float]}]
        """
        self.connect()
        with self.conn.cursor() as cur:
            for doc in docs:
                cur.execute(
                    """
                    INSERT INTO documents (filename, page_num, chunk_index, content, embedding)
                    VALUES (%(filename)s, %(page_num)s, %(chunk_index)s, %(content)s, %(embedding)s)
                    """,
                    doc
                )
            self.conn.commit()

    def similarity_search(self, query_embedding: List[float], top_k: int = 5) -> List[dict]:
        self.connect()
        with self.conn.cursor() as cur:
            cur.execute(
                """
                SELECT filename, page_num, content, 1 - (embedding <=> %s) AS similarity
                FROM documents
                ORDER BY embedding <=> %s
                LIMIT %s
                """,
                (query_embedding, query_embedding, top_k)
            )
            return [{"filename": r[0], "page_num": r[1], "content": r[2], "similarity": r[3]} for r in cur.fetchall()]

db = PGVectorDB()
