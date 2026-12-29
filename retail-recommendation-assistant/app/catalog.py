import csv
import hashlib
from pathlib import Path

import chromadb
from chromadb.api.types import Documents, Embeddings

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "products.csv"


class StableTextEmbedding:
    """Create deterministic embeddings without downloading a remote model."""

    @staticmethod
    def name() -> str:
        return "stable_text"

    @staticmethod
    def build_from_config(config):
        return StableTextEmbedding()

    def get_config(self) -> dict:
        return {}

    def __call__(self, input: Documents) -> Embeddings:
        embeddings = []
        for text in input:
            vector = [0.0] * 256
            for token in text.lower().split():
                digest = hashlib.sha256(token.encode("utf-8")).digest()
                index = int.from_bytes(digest[:2], "big") % len(vector)
                sign = 1.0 if digest[2] % 2 == 0 else -1.0
                vector[index] += sign
            embeddings.append(vector)
        return embeddings


def load_products(path: Path = DATA_FILE) -> list[dict]:
    products = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            meta = {
                "product_id": row["product_id"],
                "name": row["name"],
                "brand": row["brand"],
                "brand_key": row["brand"].lower(),
                "category": row["category"].lower(),
                "price": float(row["price"]),
                "in_stock": row["in_stock"].lower() == "true",
            }
            for size in row["sizes"].split("|"):
                meta[f"size_{size.upper()}"] = True
            document = f"{row['name']}. {row['brand']} {row['category']}. {row['description']}"
            products.append({"id": row["product_id"], "document": document, "metadata": meta})
    return products


def build_collection():
    """Index the catalog in an in-memory ChromaDB collection."""
    client = chromadb.Client()
    collection = client.get_or_create_collection(
        "products",
        embedding_function=StableTextEmbedding(),
    )
    products = load_products()
    collection.upsert(
        ids=[p["id"] for p in products],
        documents=[p["document"] for p in products],
        metadatas=[p["metadata"] for p in products],
    )
    return collection
