from fastapi import FastAPI
from pydantic import BaseModel
from app.agent import answer_question

app = FastAPI(title="Agentic RAG System")

# -------- Request schema --------
class QueryRequest(BaseModel):
    question: str

# -------- Health check --------
@app.get("/")
def health():
    return {"status": "ok"}

# -------- Query endpoint --------
@app.post("/query")
def query_document(req: QueryRequest):
    answer = answer_question(req.question)

    return {
        "question": req.question,
        "answer": answer
    }
