from fastapi import FastAPI
from pydantic import BaseModel

# Builds the vector store and chain on import (the Gradio UI only starts when run directly).
from hr_employee_rag import conversation_chain

app = FastAPI()

class Query(BaseModel):
    question: str

@app.get("/")
def root():
    return {"message": "HR Employee RAG system live!"}

@app.post("/query")
def query_employee(data: Query):
    result = conversation_chain.invoke({"question": data.question})
    return {"answer": result["answer"]}

