from app.models import Preferences


def build_where(prefs: Preferences, purchased_ids: list[str]) -> dict:
    """Turn preferences into a ChromaDB metadata filter."""
    conditions: list[dict] = [{"in_stock": True}]
    if prefs.brand:
        conditions.append({"brand_key": prefs.brand.strip().lower()})
    if prefs.category:
        conditions.append({"category": prefs.category.strip().lower()})
    if prefs.min_price is not None:
        conditions.append({"price": {"$gte": prefs.min_price}})
    if prefs.max_price is not None:
        conditions.append({"price": {"$lte": prefs.max_price}})
    if prefs.size:
        conditions.append({f"size_{prefs.size.strip().upper()}": True})
    if purchased_ids:
        conditions.append({"product_id": {"$nin": purchased_ids}})
    # ChromaDB needs at least two conditions inside $and
    return conditions[0] if len(conditions) == 1 else {"$and": conditions}


def explain(prefs: Preferences, product: dict) -> str:
    """Explain a recommendation using only the product's real attributes."""
    reasons = []
    if prefs.category:
        reasons.append(f"matches your {product['category']} search")
    if prefs.brand:
        reasons.append(f"is from {product['brand']}")
    if prefs.max_price is not None or prefs.min_price is not None:
        reasons.append(f"fits your budget at Rs {product['price']:.0f}")
    if prefs.size:
        reasons.append(f"is available in size {prefs.size.upper()}")
    reasons.append("is in stock")
    return f"{product['name']} " + ", ".join(reasons) + "."
