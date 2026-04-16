"""FastAPI application entrypoint."""

from fastapi import FastAPI

from src.pipeline import run_pipeline

app = FastAPI(title="IA News Agent")


@app.get("/")
def read_root() -> dict:
    """Basic health endpoint."""
    return {"message": "IA News Agent API online"}


@app.get("/pipeline")
def run() -> dict:
    """Execute the current pipeline stub."""
    return run_pipeline()
