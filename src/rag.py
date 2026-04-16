"""Retrieval augmented generation module."""

from __future__ import annotations

import re
from typing import Any


def _tokenize(text: str) -> set[str]:
    return {token for token in re.findall(r"[a-zA-Z]{3,}", text.lower())}


def retrieve(query: str, articles: list[dict[str, Any]]) -> dict:
    """Run a lightweight retrieval step over processed articles."""
    query_terms = _tokenize(query)
    ranked_matches = []

    for article in articles:
        haystack = " ".join(
            [
                article["title"],
                article["summary"],
                article["content"],
                " ".join(article["keywords"]),
                article["category"],
            ]
        )
        overlap = sorted(query_terms.intersection(_tokenize(haystack)))
        if overlap:
            ranked_matches.append(
                {
                    "id": article["id"],
                    "title": article["title"],
                    "summary": article["summary"],
                    "source": article["source"],
                    "category": article["category"],
                    "score": len(overlap),
                    "matched_terms": overlap,
                }
            )

    ranked_matches.sort(key=lambda item: item["score"], reverse=True)
    answer = (
        ranked_matches[0]["summary"]
        if ranked_matches
        else "Nenhum contexto relevante foi encontrado para essa consulta."
    )
    return {
        "status": "success",
        "stage": "rag",
        "query": query,
        "matches": ranked_matches[:3],
        "answer": answer,
    }
