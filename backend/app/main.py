from fastapi import FastAPI
app = FastAPI(
    title="Youtube RAG API",
    version="1.0.0")
@app.get("/")
def home():
    return {"message": "Youtube RAG Backend running"}