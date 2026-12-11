import unittest
from batches import compare, unique_object


class PlannerTests(unittest.TestCase):
    def test_padding(self):
        result = compare(dict(a=2, b=8, c=2, d=8), 16)
        self.assertEqual(result["input_order"]["padding"], 12)
        self.assertEqual(result["length_order"]["padding"], 0)

    def test_exact_limit(self):
        rows = compare(dict(a=5, b=5), 10)["input_order"]["batches"]
        self.assertEqual(rows, [dict(ids=["a", "b"], width=5, tokens=10)])

    def test_partition(self):
        lengths = dict(a=7, b=1, c=6, d=2, e=7)
        for plan in compare(lengths, 14).values():
            self.assertCountEqual([i for b in plan["batches"] for i in b["ids"]], lengths)
            self.assertTrue(all(b["tokens"] <= 14 for b in plan["batches"]))

    def test_invalid(self):
        for value in [True, 0, 17, 2.5]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                compare(dict(a=value), 16)

    def test_empty(self):
        self.assertEqual(compare({}, 2)["input_order"]["batches"], [])

    def test_duplicates(self):
        with self.assertRaises(ValueError):
            unique_object([("a", 1), ("a", 2)])
