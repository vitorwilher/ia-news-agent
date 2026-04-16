# ia-news-agent

Estrutura inicial para um agente de notícias com ingestão, processamento, RAG e API.

## Estrutura

- `data/`: armazenamento local de arquivos e artefatos
- `src/`: módulos principais do pipeline
- `api/`: aplicação da API

## Como começar

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn api.app:app --reload
```

## Próximos passos

- implementar ingestão de fontes de notícia
- normalizar e enriquecer documentos
- conectar a base vetorial para RAG
- orquestrar o pipeline fim a fim
