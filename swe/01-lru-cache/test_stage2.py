import inspect
import time
import unittest

import lru_cache
from lru_cache import LRUCache


class Stage2(unittest.TestCase):
    def test_no_shortcuts(self):
        src = inspect.getsource(lru_cache)
        for banned in ("OrderedDict", "functools", "lru_cache("):
            self.assertNotIn(banned, src, f"Stage 2 is about writing the list yourself: found {banned!r}")

    def test_stage1_behaviour_still_holds(self):
        c = LRUCache(2)
        c.put("a", 1)
        c.put("b", 2)
        c.get("a")
        c.put("c", 3)
        self.assertEqual(c.get("a"), 1)
        self.assertIsNone(c.get("b"))

    def test_scales_roughly_linearly(self):
        """A list-based stage 1 slows down badly as capacity grows. O(1) doesn't."""
        def run(capacity, ops=40_000):
            c = LRUCache(capacity)
            start = time.perf_counter()
            for i in range(ops):
                c.put(i % (capacity * 2), i)
                c.get((i * 7) % (capacity * 2))
            return time.perf_counter() - start

        small = run(100)
        large = run(20_000)
        # Same number of operations, 200x the capacity. O(1) should be well under 5x slower.
        self.assertLess(large, small * 5 + 0.05,
                        f"capacity 100: {small:.3f}s, capacity 20000: {large:.3f}s. Looks O(n).")

    def test_many_evictions_keep_the_right_keys(self):
        c = LRUCache(1000)
        for i in range(10_000):
            c.put(i, i)
        self.assertIsNone(c.get(8999))
        self.assertEqual(c.get(9000), 9000)
        self.assertEqual(c.get(9999), 9999)


if __name__ == "__main__":
    unittest.main()
