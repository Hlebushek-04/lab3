import os
import psycopg
from fastapi import FastAPI, Query

app = FastAPI(title="Threat Modeling Demo API")
DB_DSN = os.environ["DATABASE_URL"]

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/items")
def get_items(q: str = Query(default="")):
    with psycopg.connect(DB_DSN) as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id, name FROM items WHERE name ILIKE %s ORDER BY id",
                (f"%{q}%",),
            )
            return [{"id": r[0], "name": r[1]} for r in cur.fetchall()]
