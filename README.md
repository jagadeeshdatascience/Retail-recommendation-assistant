# Retail Personalized Product Recommendation Assistant

A FastAPI service that reads a shopper's request in plain English, turns it into filters using an LLM, and recommends matching in-stock products with a short explanation for each.

## Features

- Extracts brand, category, price range and size from a request
- Filters products by those preferences using ChromaDB metadata
- Ranks the matches with semantic search
- Skips out-of-stock and previously purchased products
- Explains each recommendation using the product's own attributes

## Tech stack

Python, FastAPI, Pydantic, LangChain, OpenAI API, ChromaDB, pytest

## How it works

1. The catalog in `data/products.csv` is indexed in an in-memory ChromaDB collection at startup.
2. The LLM converts the shopper's request into structured preferences.
3. The preferences become metadata filters.
4. Semantic search ranks the remaining products.

## Project structure

```
app/
  main.py       API and the /recommend endpoint
  llm.py        Preference extraction with the LLM
  filters.py    Metadata filters and explanations
  catalog.py    Catalog loading and indexing
  models.py     Request and response models
data/
  products.csv  Sample catalog (12 products)
tests/
  test_filters.py
```

## Setup

You need Python 3.10 or later and an OpenAI API key.

```bash
git clone https://github.com/jagadeeshdatascience/Retail-recommendation-assistant.git
cd Retail-recommendation-assistant
python -m venv .venv
source .venv/bin/activate        # Git Bash on Windows: source .venv/Scripts/activate
pip install -r requirements.txt
cp .env.example .env             # then add your OpenAI API key
uvicorn app.main:app --reload
```

The first run may take longer because ChromaDB downloads its embedding model.

## Usage

Open http://127.0.0.1:8000/docs and try `POST /recommend`:

```json
{
  "query": "running shoes under 4000 in size 9",
  "purchased_ids": ["P003"],
  "limit": 3
}
```

Example recommendation from the response:

```json
{
  "product_id": "P001",
  "name": "AeroRun Running Shoes",
  "brand": "Stride",
  "price": 2999.0,
  "explanation": "AeroRun Running Shoes matches your shoes search, fits your budget at Rs 2999, is available in size 9, is in stock."
}
```

## Tests

```bash
pytest
```

The tests cover the filters and explanations and do not need an API key.

## Limitations and next steps

- Uses a small sample catalog
- The index is rebuilt in memory on every start
- No user accounts or stored purchase history; purchased IDs are sent with each request
