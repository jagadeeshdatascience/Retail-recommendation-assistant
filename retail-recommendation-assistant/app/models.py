from typing import Optional

from pydantic import BaseModel, Field


class Preferences(BaseModel):
    """Structured filters extracted from a shopper's request."""

    search_text: str = Field(description="What the shopper wants, for semantic search")
    brand: Optional[str] = Field(None, description="Brand, only if the shopper names one")
    category: Optional[str] = Field(
        None, description="One of: shoes, t-shirts, jeans, jackets, shorts"
    )
    min_price: Optional[float] = None
    max_price: Optional[float] = None
    size: Optional[str] = None


class RecommendRequest(BaseModel):
    query: str = Field(min_length=3, max_length=500)
    purchased_ids: list[str] = []
    limit: int = Field(3, ge=1, le=10)


class Recommendation(BaseModel):
    product_id: str
    name: str
    brand: str
    price: float
    explanation: str


class RecommendResponse(BaseModel):
    preferences: Preferences
    recommendations: list[Recommendation]
