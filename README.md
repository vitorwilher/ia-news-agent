# IA News Agent

Um projeto base para construir um agente de notícias com pipeline de ingestão, processamento, recuperação contextual com RAG e exposição via API.

## Visão Geral

O objetivo deste repositório é servir como ponto de partida para um sistema capaz de:

- coletar notícias de múltiplas fontes
- tratar e estruturar o conteúdo bruto
- enriquecer a busca com contexto usando RAG
- disponibilizar resultados por uma API simples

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

- `src/ingestion.py`: ponto de entrada para captura de notícias
- `src/processing.py`: limpeza, normalização e enriquecimento dos dados
- `src/rag.py`: recuperação de contexto e geração assistida
- `src/pipeline.py`: orquestração das etapas principais
- `api/app.py`: API FastAPI para expor o projeto

## Como Rodar Localmente

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn api.app:app --reload
```

Depois, acesse:

- `http://127.0.0.1:8000/`
- `http://127.0.0.1:8000/pipeline`

## Roadmap Inicial

- integrar fontes reais de notícias
- criar persistência em `data/`
- adicionar indexação vetorial para RAG
- expor endpoints para consulta e monitoramento
- preparar ambiente para deploy

## Stack Atual

- Python
- FastAPI
- Uvicorn
- Pydantic

## Status

Projeto em fase inicial, com estrutura base pronta para evolução.
