from app.filters import build_where, explain
from app.models import Preferences


def test_only_in_stock_by_default():
    assert build_where(Preferences(search_text="shoes"), []) == {"in_stock": True}


def test_excludes_purchased_and_applies_budget():
    prefs = Preferences(search_text="shoes", category="Shoes", max_price=3000)
    conditions = build_where(prefs, ["P001"])["$and"]
    assert {"category": "shoes"} in conditions
    assert {"price": {"$lte": 3000}} in conditions
    assert {"product_id": {"$nin": ["P001"]}} in conditions


def test_explanation_uses_product_attributes():
    prefs = Preferences(search_text="tee", size="m", max_price=1000)
    text = explain(prefs, {"name": "Tee", "category": "t-shirts", "brand": "Urban", "price": 599.0})
    assert "Rs 599" in text and "size M" in text
