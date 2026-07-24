from fastapi import FastAPI
from pydantic import BaseModel

from app.rag.pipeline import ask


app = FastAPI()


class QuestionRequest(BaseModel):
    question: str


@app.get("/health")
def health():
    return {
        "status": "ok"
    }


@app.post("/chat")
def chat(request: QuestionRequest):

    answer = ask(request.question)

    return {
        "answer": answer
    }
