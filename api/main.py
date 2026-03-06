
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Security Vulnerability Assistant")

class Query(BaseModel):
    question: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ask")
def ask(q: Query):
    return {
        "question": q.question,
        "answer": "Query processing and AI summary will be implemented here."
    }
