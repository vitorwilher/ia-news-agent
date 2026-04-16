"""Pipeline orchestration module."""

from src.ingestion import ingest
from src.processing import process
from src.rag import retrieve


def run_pipeline() -> dict:
    """Execute the main project stages in sequence."""
    return {
        "ingestion": ingest(),
        "processing": process(),
        "rag": retrieve(),
    }
