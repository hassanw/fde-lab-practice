import random
import threading
import unittest

from lru_cache import LRUCache


class FakeClock:
    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now


class Stage4TTL(unittest.TestCase):
    def setUp(self):
        self.clock = FakeClock()
        self.c = LRUCache(3, ttl=10, clock=self.clock)

    def test_value_lives_until_ttl(self):
        self.c.put("a", 1)
        self.clock.now = 9.9
        self.assertEqual(self.c.get("a"), 1)

    def test_value_expires(self):
        self.c.put("a", 1)
        self.clock.now = 10.0
        self.assertIsNone(self.c.get("a"))
        self.assertNotIn("a", self.c)
        self.assertIsNone(self.c.peek("a"))

    def test_put_resets_ttl(self):
        self.c.put("a", 1)
        self.clock.now = 8
        self.c.put("a", 2)
        self.clock.now = 15
        self.assertEqual(self.c.get("a"), 2)

    def test_get_does_not_reset_ttl(self):
        self.c.put("a", 1)
        self.clock.now = 8
        self.c.get("a")
        self.clock.now = 11
        self.assertIsNone(self.c.get("a"))

    def test_expired_get_is_a_miss(self):
        self.c.put("a", 1)
        self.clock.now = 20
        self.c.get("a")
        self.assertEqual(self.c.stats()["misses"], 1)

    def test_len_ignores_expired(self):
        self.c.put("a", 1)
        self.clock.now = 5
        self.c.put("b", 2)
        self.clock.now = 12
        self.assertEqual(len(self.c), 1)

    def test_no_ttl_means_forever(self):
        clock = FakeClock()
        c = LRUCache(2, clock=clock)
        c.put("a", 1)
        clock.now = 10**9
        self.assertEqual(c.get("a"), 1)


class Stage4Threads(unittest.TestCase):
    def test_concurrent_access_stays_consistent(self):
        cap = 50
        c = LRUCache(cap)
        errors = []

        def worker(seed):
            rng = random.Random(seed)
            try:
                for _ in range(5_000):
                    k = rng.randrange(200)
                    if rng.random() < 0.5:
                        c.put(k, k * 2)
                    else:
                        v = c.get(k)
                        if v is not None and v != k * 2:
                            errors.append(f"key {k} had value {v}")
                    if len(c) > cap:
                        errors.append(f"size {len(c)} over capacity")
            except Exception as e:  # noqa: BLE001
                errors.append(repr(e))

        threads = [threading.Thread(target=worker, args=(i,)) for i in range(8)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()

        self.assertEqual(errors[:5], [])
        self.assertLessEqual(len(c), cap)
        # Walk the cache and make sure every key is still readable.
        found = sum(1 for k in range(200) if k in c)
        self.assertEqual(found, len(c))


if __name__ == "__main__":
    unittest.main()
