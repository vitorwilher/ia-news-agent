"""News processing module."""

from __future__ import annotations

import re
from typing import Any


STOPWORDS = {
    "a",
    "ao",
    "as",
    "com",
    "da",
    "das",
    "de",
    "do",
    "dos",
    "e",
    "em",
    "na",
    "no",
    "nos",
    "o",
    "os",
    "para",
    "por",
    "um",
    "uma",
}


def _slugify(value: str) -> str:
    cleaned = re.sub(r"[^a-z0-9]+", "-", value.lower())
    return cleaned.strip("-")


def _extract_keywords(text: str) -> list[str]:
    terms: list[str] = []
    for term in re.findall(r"[a-zA-Z]{4,}", text.lower()):
        if term not in STOPWORDS and term not in terms:
            terms.append(term)
    return terms[:6]


def process(articles: list[dict[str, Any]]) -> dict:
    """Normalize raw news items into a cleaner internal structure."""
    processed_articles = []
    for article in articles:
        summary = article["content"][:140].rstrip(".") + "."
        normalized = {
            "id": _slugify(article["title"]),
            "source": article["source"],
            "title": article["title"].strip(),
            "content": article["content"].strip(),
            "summary": summary,
            "published_at": article["published_at"],
            "url": article["url"],
            "category": article["category"],
            "keywords": _extract_keywords(
                f"{article['title']} {article['content']} {article['category']}"
            ),
        }
        processed_articles.append(normalized)
    return {
        "status": "success",
        "stage": "processing",
        "count": len(processed_articles),
        "articles": processed_articles,
    }
