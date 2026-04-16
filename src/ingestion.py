"""News source ingestion module."""

from datetime import UTC, datetime


def ingest() -> dict:
    """Collect a small curated batch of raw news items for the MVP."""
    collected_at = datetime.now(UTC).isoformat()
    articles = [
        {
            "source": "Agencia Brasil",
            "title": "Banco Central anuncia novas medidas para ampliar acesso ao credito",
            "content": (
                "As novas medidas buscam reduzir burocracia, melhorar a "
                "analise de risco e ampliar a oferta de credito para pequenas "
                "e medias empresas."
            ),
            "published_at": "2026-04-15T08:00:00Z",
            "url": "https://example.com/noticias/credito",
            "category": "economia",
        },
        {
            "source": "G1",
            "title": "Startups brasileiras aceleram uso de IA em atendimento ao cliente",
            "content": (
                "Empresas de tecnologia estao investindo em agentes de IA para "
                "automatizar suporte, vendas e analise de conversas com clientes."
            ),
            "published_at": "2026-04-15T10:30:00Z",
            "url": "https://example.com/noticias/startups-ia",
            "category": "tecnologia",
        },
        {
            "source": "Folha",
            "title": "Seca prolongada pressiona producao agricola em regioes do Centro-Oeste",
            "content": (
                "Produtores relatam perda de produtividade e revisao das "
                "estimativas para a safra, com impacto nos custos logísticos e "
                "no planejamento do setor."
            ),
            "published_at": "2026-04-15T11:15:00Z",
            "url": "https://example.com/noticias/seca-agricultura",
            "category": "agronegocio",
        },
    ]
    return {
        "status": "success",
        "stage": "ingestion",
        "collected_at": collected_at,
        "count": len(articles),
        "articles": articles,
    }
