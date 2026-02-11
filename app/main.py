from fastapi import FastAPI
from rich import print

app = FastAPI(title="FastAPI Template")

@app.get("/")
def root():
    return {"status": "ok"}

@app.get("/health")
def health():
    return {"health": "green"}
