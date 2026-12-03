# Product Recommendations

A recommender that only suggests items from the catalog you pass in, inside the budget, with at least one shared tag.

Suggest catalog items that share the customer's tags and fit the budget.

## Features

- Items over the budget are dropped.
- A shared tag is required.
- More shared tags rank higher.
- A tie breaks toward the lower price.

## Quick start

```bash
python product_recommendations.py
python test_product_recommendations.py
```

## Example

```python
from product_recommendations import recommend
print(recommend({'tags':['covered'],'budget':30}, [{'id':'a','tags':['covered'],'price':20},{'id':'b','tags':['outdoor'],'price':10}])[0]['id'])
```

## How it fits together

The score is the number of shared tags. Price is the tie break, not a hidden margin. An item with no shared tag is not recommended even if it is cheap.

## Limits

This does not learn from past orders. When you have order history, replace the tag overlap with that evidence and keep the same budget check.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys, and it does not promise revenue.

## License

MIT
