"""In-memory store for the skeleton. A3: replace with PostgreSQL/PostGIS
(see infra/postgres/init.sql) behind the same interface."""
from collections import defaultdict, deque
from .schemas import Reading


class Store:
    def __init__(self, maxlen: int = 500):
        self._h: dict[str, deque[Reading]] = defaultdict(lambda: deque(maxlen=maxlen))

    def add(self, r: Reading) -> None:
        self._h[r.node_id].append(r)

    def history(self, node_id: str) -> list[Reading]:
        return list(self._h[node_id])

    def node_ids(self) -> list[str]:
        return list(self._h.keys())

    def clear(self) -> None:
        self._h.clear()


STORE = Store()
