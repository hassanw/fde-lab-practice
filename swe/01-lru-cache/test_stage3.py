import unittest

from lru_cache import LRUCache


class Stage3(unittest.TestCase):
    def test_len(self):
        c = LRUCache(2)
        self.assertEqual(len(c), 0)
        c.put("a", 1)
        c.put("b", 2)
        c.put("c", 3)
        self.assertEqual(len(c), 2)

    def test_contains_does_not_count_as_use(self):
        c = LRUCache(2)
        c.put("a", 1)
        c.put("b", 2)
        self.assertIn("a", c)
        c.put("c", 3)
        self.assertNotIn("a", c)

    def test_peek_does_not_count_as_use(self):
        c = LRUCache(2)
        c.put("a", 1)
        c.put("b", 2)
        self.assertEqual(c.peek("a"), 1)
        c.put("c", 3)
        self.assertIsNone(c.peek("a"))
        self.assertEqual(c.peek("zzz", "nope"), "nope")

    def test_delete(self):
        c = LRUCache(2)
        c.put("a", 1)
        self.assertTrue(c.delete("a"))
        self.assertFalse(c.delete("a"))
        self.assertEqual(len(c), 0)
        c.put("b", 2)
        c.put("c", 3)
        self.assertEqual(len(c), 2)

    def test_delete_then_refill(self):
        c = LRUCache(2)
        c.put("a", 1)
        c.put("b", 2)
        c.delete("a")
        c.put("c", 3)
        c.put("d", 4)
        self.assertIsNone(c.get("b"))
        self.assertEqual((c.get("c"), c.get("d")), (3, 4))

    def test_resize_down_evicts_lru(self):
        c = LRUCache(4)
        for k in "abcd":
            c.put(k, k)
        c.get("a")
        c.resize(2)
        self.assertEqual(len(c), 2)
        self.assertIn("a", c)
        self.assertIn("d", c)
        self.assertNotIn("b", c)

    def test_resize_up(self):
        c = LRUCache(1)
        c.resize(3)
        for k in "abc":
            c.put(k, k)
        self.assertEqual(len(c), 3)

    def test_bad_capacity(self):
        for bad in (0, -1, 1.5, "3", None, True):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    LRUCache(bad)
        c = LRUCache(2)
        with self.assertRaises(ValueError):
            c.resize(0)

    def test_stats(self):
        c = LRUCache(2)
        c.put("a", 1)
        c.get("a")
        c.get("x")
        c.put("b", 2)
        c.put("c", 3)
        c.peek("b")  # peek is not a hit or a miss
        self.assertEqual(c.stats(), {"hits": 1, "misses": 1, "evictions": 1})

    def test_resize_evictions_count(self):
        c = LRUCache(3)
        for k in "abc":
            c.put(k, k)
        c.resize(1)
        self.assertEqual(c.stats()["evictions"], 2)


if __name__ == "__main__":
    unittest.main()
