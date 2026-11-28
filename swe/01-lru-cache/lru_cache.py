"""LRU cache, written by hand. See README.md for the stages.

No AI tools for this file.
"""
from __future__ import annotations

import time
from typing import Any, Callable, Hashable


class LRUCache:
    def __init__(
        self,
        capacity: int,
        ttl: float | None = None,                      # stage 4
        clock: Callable[[], float] = time.monotonic,   # stage 4
    ) -> None:
        raise NotImplementedError

    # Stage 1 and 2
    def get(self, key: Hashable, default: Any = None) -> Any:
        raise NotImplementedError

    def put(self, key: Hashable, value: Any) -> None:
        raise NotImplementedError

    # Stage 3
    def __len__(self) -> int:
        raise NotImplementedError

    def __contains__(self, key: object) -> bool:
        raise NotImplementedError

    def peek(self, key: Hashable, default: Any = None) -> Any:
        raise NotImplementedError

    def delete(self, key: Hashable) -> bool:
        raise NotImplementedError

    def resize(self, new_capacity: int) -> None:
        raise NotImplementedError

    def stats(self) -> dict[str, int]:
        raise NotImplementedError
