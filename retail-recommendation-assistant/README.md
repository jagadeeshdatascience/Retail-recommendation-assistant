# Retail Personalized Product Recommendation Assistant

A FastAPI service that turns a shopper's request into metadata filters using an LLM,
then ranks matching in-stock products with semantic search in ChromaDB.

**Tech:** Python, LangChain, ChromaDB, OpenAI API, FastAPI, Pydantic

## How it works
1. The product catalog (`data/products.csv`, sample data) is indexed in ChromaDB.
2. The LLM returns structured preferences (brand, category, price, size).
3. Preferences become metadata filters; out-of-stock and purchased items are excluded.
4. Semantic search ranks what is left, and each result gets an attribute-based explanation.

## Run
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # add your OpenAI API key
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs and try `POST /recommend`:
```json
{"query": "running shoes under 4000 in size 9", "purchased_ids": ["P003"], "limit": 3}
```

## Test
```bash
pytest
```
