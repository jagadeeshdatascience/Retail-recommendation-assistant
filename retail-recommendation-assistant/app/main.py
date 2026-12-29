from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI

from app.catalog import build_collection
from app.filters import build_where, explain
from app.llm import extract_preferences
from app.models import Recommendation, RecommendRequest, RecommendResponse

load_dotenv()
state = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    state["collection"] = build_collection()
    yield


app = FastAPI(title="Retail Recommendation Assistant", lifespan=lifespan)


@app.post("/recommend", response_model=RecommendResponse)
def recommend(request: RecommendRequest):
    prefs = extract_preferences(request.query)
    result = state["collection"].query(
        query_texts=[prefs.search_text],
        n_results=request.limit,
        where=build_where(prefs, request.purchased_ids),
    )
    recommendations = [
        Recommendation(
            product_id=m["product_id"],
            name=m["name"],
            brand=m["brand"],
            price=m["price"],
            explanation=explain(prefs, m),
        )
        for m in result["metadatas"][0]
    ]
    return RecommendResponse(preferences=prefs, recommendations=recommendations)