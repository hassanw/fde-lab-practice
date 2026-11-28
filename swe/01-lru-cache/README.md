# SWE 01: LRU cache, by hand

**No AI for this one.** No coding agent, no chat assistant, no autocomplete from an AI model. Turn it off in your editor before you start. Python docs and a notebook are fine.

The goal is to check that the fundamentals are still there when the tools are not: a hash map, a linked list, edge cases, and clean tests. It's also a very common interview warm-up, so it's worth being able to do in about 30 minutes.

## What an LRU cache is

A key-value store with a fixed capacity. When it's full and you add a new key, it throws out the key that was **least recently used**. Both reading a key and writing it count as "using" it.

## How to work

1. Implement `lru_cache.py`. The method signatures are there already.
2. Do the stages in order. Each one has its own test file.
3. Don't read the next stage's tests until the current stage passes.
4. Time yourself. Note it in the table at the bottom.

```bash
python3 -m unittest test_stage1 -v
python3 -m unittest test_stage2 -v
python3 -m unittest test_stage3 -v
python3 -m unittest test_stage4 -v
python3 -m unittest discover -v     # everything
```

## Stage 1: make it work

`LRUCache(capacity)` with `get(key, default=None)` and `put(key, value)`.

- `get` returns the value, or `default` if the key isn't there, and marks the key as recently used.
- `put` adds or updates the key and marks it as recently used. If that pushes the size over capacity, evict the least recently used key.
- Any approach is fine here. A list and a dict will do.

## Stage 2: make it O(1)

Rewrite so `get` and `put` are O(1).

- Use a dict plus a doubly linked list you write yourself.
- Don't use `collections.OrderedDict` or `functools.lru_cache`. The tests check.
- Sentinel head and tail nodes make the edge cases much easier. Try it without first if you want to feel why.

## Stage 3: make it useful

- `len(cache)` and `key in cache`. Checking membership must **not** count as a use.
- `peek(key, default=None)`: read without changing recency.
- `delete(key)`: remove a key, return `True` if it was there.
- `resize(new_capacity)`: change capacity, evicting LRU keys if it shrinks.
- `stats()`: returns a dict with `hits`, `misses` and `evictions`.
- `capacity` must be a positive int (and not a bool). Anything else raises `ValueError`.

## Stage 4: make it safe

- Optional `ttl` (seconds) in the constructor. Expired keys behave as if they aren't there.
- Take a `clock` argument (default `time.monotonic`) so tests can control time without sleeping.
- Make it thread-safe. Several threads calling `get` and `put` at once must never corrupt the list or go over capacity.

## Questions to answer afterwards

Write short answers in `NOTES.md`. These are the follow-ups interviewers ask.

1. Why a doubly linked list and not a singly linked one?
2. What do the sentinel nodes buy you?
3. Where does your lock go, and could a read-write lock help? Why or why not?
4. Is an expired key removed when it expires, or when someone touches it? What's the trade-off?
5. How would this change if the cache were shared across several machines?
6. When would LRU be the wrong eviction policy? What would you use instead?

## My times

| Stage | Date | Time taken | Where I got stuck |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
