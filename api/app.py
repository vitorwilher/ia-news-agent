"""FastAPI application entrypoint."""

from fastapi import FastAPI, HTTPException, Query

from src.pipeline import load_articles, query_articles, run_pipeline

app = FastAPI(title="IA News Agent", version="0.1.0")


@app.get("/")
def read_root() -> dict:
    """Basic health endpoint."""
    return {
        "message": "IA News Agent API online",
        "endpoints": ["/pipeline/run", "/news", "/news/{article_id}", "/search"],
    }


@app.post("/pipeline/run")
def run() -> dict:
    """Execute the MVP pipeline and persist the processed collection."""
    return run_pipeline()


@app.get("/news")
def list_news() -> dict:
    """Return processed articles, running the pipeline if needed."""
    articles = load_articles()
    if not articles:
        articles = run_pipeline()["articles"]
    return {"count": len(articles), "articles": articles}


@app.get("/news/{article_id}")
def get_news(article_id: str) -> dict:
    """Return a single article by identifier."""
    articles = load_articles()
    if not articles:
        articles = run_pipeline()["articles"]
    for article in articles:
        if article["id"] == article_id:
            return article
    raise HTTPException(status_code=404, detail="Article not found")


@app.get("/search")
def search(query: str = Query(..., min_length=3)) -> dict:
    """Run a lightweight contextual search over processed news."""
    return query_articles(query)
