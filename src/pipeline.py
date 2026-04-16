"""Pipeline orchestration module."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from src.ingestion import ingest
from src.processing import process
from src.rag import retrieve

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
ARTICLES_PATH = DATA_DIR / "processed_news.json"


def _write_articles(articles: list[dict[str, Any]]) -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    ARTICLES_PATH.write_text(
        json.dumps(articles, indent=2, ensure_ascii=True),
        encoding="utf-8",
    )


def load_articles() -> list[dict[str, Any]]:
    """Load processed articles from local storage."""
    if not ARTICLES_PATH.exists():
        return []
    return json.loads(ARTICLES_PATH.read_text(encoding="utf-8"))


def run_pipeline() -> dict:
    """Execute ingestion and processing, then persist the dataset."""
    ingestion_result = ingest()
    processing_result = process(ingestion_result["articles"])
    _write_articles(processing_result["articles"])
    return {
        "status": "success",
        "ingestion": {
            "count": ingestion_result["count"],
            "collected_at": ingestion_result["collected_at"],
        },
        "processing": {
            "count": processing_result["count"],
        },
        "saved_to": str(ARTICLES_PATH),
        "articles": processing_result["articles"],
    }


def query_articles(query: str) -> dict:
    """Search the stored article collection using the RAG module."""
    articles = load_articles()
    if not articles:
        pipeline_result = run_pipeline()
        articles = pipeline_result["articles"]
    return retrieve(query, articles)
