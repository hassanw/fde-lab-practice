import unittest

from lru_cache import LRUCache


class Stage1(unittest.TestCase):
    def test_get_missing_returns_default(self):
        c = LRUCache(2)
        self.assertIsNone(c.get("a"))
        self.assertEqual(c.get("a", -1), -1)

    def test_put_then_get(self):
        c = LRUCache(2)
        c.put("a", 1)
        self.assertEqual(c.get("a"), 1)

    def test_evicts_least_recently_used(self):
        c = LRUCache(2)
        c.put("a", 1)
        c.put("b", 2)
        c.put("c", 3)
        self.assertIsNone(c.get("a"))
        self.assertEqual(c.get("b"), 2)
        self.assertEqual(c.get("c"), 3)

    def test_get_counts_as_use(self):
        c = LRUCache(2)
        c.put("a", 1)
        c.put("b", 2)
        c.get("a")
        c.put("c", 3)
        self.assertEqual(c.get("a"), 1)
        self.assertIsNone(c.get("b"))

    def test_update_counts_as_use_and_does_not_grow(self):
        c = LRUCache(2)
        c.put("a", 1)
        c.put("b", 2)
        c.put("a", 10)
        c.put("c", 3)
        self.assertEqual(c.get("a"), 10)
        self.assertIsNone(c.get("b"))
        self.assertEqual(c.get("c"), 3)

    def test_capacity_one(self):
        c = LRUCache(1)
        c.put("a", 1)
        c.put("b", 2)
        self.assertIsNone(c.get("a"))
        self.assertEqual(c.get("b"), 2)

    def test_falsy_values_are_real_values(self):
        c = LRUCache(3)
        c.put("zero", 0)
        c.put("none", None)
        c.put("empty", "")
        self.assertEqual(c.get("zero", "missing"), 0)
        self.assertIsNone(c.get("none", "missing"))
        self.assertEqual(c.get("empty", "missing"), "")

    def test_mixed_key_types(self):
        c = LRUCache(3)
        c.put(1, "int")
        c.put("1", "str")
        c.put((1,), "tuple")
        self.assertEqual(c.get(1), "int")
        self.assertEqual(c.get("1"), "str")
        self.assertEqual(c.get((1,)), "tuple")

    def test_longer_sequence(self):
        c = LRUCache(3)
        for k in "abc":
            c.put(k, k.upper())
        c.get("a")        # order now b, c, a
        c.put("d", "D")   # evicts b
        c.get("c")        # order a, d, c
        c.put("e", "E")   # evicts a
        self.assertEqual([c.get(k) for k in "abcde"], [None, None, "C", "D", "E"])


if __name__ == "__main__":
    unittest.main()
