from fastapi import FastAPI, UploadFile, File
import shutil
import os

from parser import parse_document
from chunker import chunk_text
from embedder import generate_embeddings
from chroma_store import store_embeddings
app = FastAPI()

UPLOAD_FOLDER = "../uploads"

@app.get("/")
def home():
    return {"message": "Server running"}

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    # Save file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Parse
    text = parse_document(file_path)

    # Chunk
    chunks = chunk_text(text)

    # Embeddings
    embeddings = generate_embeddings(chunks)

    # Store
    store_embeddings(chunks, embeddings, file.filename)

    return {"message": "File uploaded and processed successfully"}