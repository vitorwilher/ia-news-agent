# IA News Agent

MVP de um agente de notícias com ingestão, processamento, busca contextual simples e API em FastAPI.

## O Que Este MVP Faz

- gera uma coleção inicial de notícias de exemplo
- processa e normaliza os dados
- salva os artigos tratados em `data/processed_news.json`
- expõe endpoints para rodar o pipeline, listar notícias e buscar contexto

## Estrutura do Projeto

```text
ia-news-agent/
├── data/
├── src/
│   ├── ingestion.py
│   ├── processing.py
│   ├── rag.py
│   └── pipeline.py
├── api/
│   └── app.py
├── requirements.txt
└── README.md
```

## Módulos

- `src/ingestion.py`: cria o lote bruto inicial de notícias
- `src/processing.py`: normaliza, resume e extrai palavras-chave
- `src/rag.py`: faz busca contextual por interseção de termos
- `src/pipeline.py`: orquestra o pipeline e persiste os dados
- `api/app.py`: expõe o MVP via FastAPI

## Como Rodar Localmente

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn api.app:app --reload
```

## Endpoints

- `GET /`: status da API
- `POST /pipeline/run`: executa ingestão e processamento
- `GET /news`: lista os artigos processados
- `GET /news/{article_id}`: retorna um artigo específico
- `GET /search?query=...`: busca contexto nos artigos

## Exemplo de Fluxo

1. Executar `POST /pipeline/run`
2. Consultar `GET /news`
3. Buscar por tema em `GET /search?query=credito empresas`

## Próximos Passos

- conectar uma fonte real de notícias via RSS ou API
- adicionar banco vetorial para um RAG mais robusto
- criar filtros por categoria, fonte e data
- adicionar testes automatizados
- preparar deploy da API
