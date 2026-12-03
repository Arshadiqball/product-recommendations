import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import product_recommendations as m
class RecommendTests(unittest.TestCase):
    def test_overlap_beats_a_cheaper_miss(self):
        rows = m.recommend({"tags": ["covered", "short"], "budget": 30}, [
            {"id": "cheap", "tags": ["outdoor"], "price": 5},
            {"id": "both", "tags": ["covered", "short"], "price": 25},
            {"id": "one", "tags": ["covered"], "price": 10},
            {"id": "over", "tags": ["covered", "short"], "price": 80},
        ])
        self.assertEqual([row["id"] for row in rows], ["both", "one"])

    def test_an_empty_need_is_rejected(self):
        with self.assertRaises(ValueError):
            m.recommend({"tags": [], "budget": 10}, [])
