from fastapi import FastAPI, HTTPException, UploadFile, File
from pathlib import Path
from config import DOCUMENT_PATH
from pydantic import BaseModel, Field
from main import ingest_document
import shutil
from rag import generate_questions

app = FastAPI(title = "Technical RAG MCQ generator", version = "1.0.0")

Path(DOCUMENT_PATH).mkdir(parents=True, exist_ok=True)


class MCQRequest(BaseModel):
    topic: str
    count: int
    top_k: int

@app.post("/documents")
def upload_document(file:UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail = "Filename is required")
    file_path = (Path(DOCUMENT_PATH)/file.filename)
    try:
        with file_path as buffer:
            shutil.copyfileobj(file.file, buffer)
        ingest_document(file_path)
    except Exception as e:
        print(e)

@app.post("/mcqs")
def create_mcqs(request: MCQRequest):
    try:
        result = generate_questions(topic = request.topic, count = request.count, top_k = request.top_k)
        return result
    except Exception as e:
        raise HTTPException(status_code = 500, detail = str(e))