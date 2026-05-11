from fastapi import FastAPI
from pydantic import BaseModel

from rag_engine import generate_grounded_answer

app = FastAPI(
    title="Clinical RAG Copilot Demo API",
    description="Synthetic healthcare knowledge assistant using a RAG-style retrieval pattern.",
    version="1.0.0",
)


class QuestionRequest(BaseModel):
    question: str


@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "clinical-rag-copilot-demo"}


@app.post("/ask")
def ask_question(request: QuestionRequest):
    return generate_grounded_answer(request.question)
