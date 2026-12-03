"""Rank catalog items against a need and a budget."""
from __future__ import annotations

def recommend(need: dict, catalog: list[dict]) -> list[dict]:
    budget = need.get("budget", 0)
    tags = set(need.get("tags", []))
    if budget <= 0 or not tags:
        raise ValueError("budget and tags are required")
    ranked = []
    for item in catalog:
        if item["price"] > budget:
            continue
        overlap = len(tags & set(item["tags"]))
        if overlap == 0:
            continue
        ranked.append((overlap, -item["price"], item["id"], item))
    ranked.sort(reverse=True)
    return [item for _overlap, _price, _id, item in ranked]

def main() -> None:
    print(recommend({"tags": ["covered"], "budget": 30}, [{"id": "a", "tags": ["covered"], "price": 20}])[0]["id"])

if __name__ == "__main__":
    main()
