import bisect
import xxhash

class ConsistentHashRing:
    def __init__(self, replicas: int = 100, seed: int = 0):
        self.replicas = replicas
        self.seed = seed
        self.ring = {}
        self.sorted_keys = []

    def _hash(self, key: str) -> int:
        return xxhash.xxh64(key, seed=self.seed).intdigest()

    def add_node(self, node: str):
        for i in range(self.replicas):
            vnode_key = f"{node}#{i}"
            h = self._hash(vnode_key)

            if h in self.ring:
                continue

            self.ring[h] = node
            bisect.insort(self.sorted_keys, h)

    def remove_node(self, node: str):
        to_remove = []
        for h, n in self.ring.items():
            if n == node:
                to_remove.append(h)

        for h in to_remove:
            del self.ring[h]
            idx = bisect.bisect_left(self.sorted_keys, h)
            del self.sorted_keys[idx]

    def get_node(self, key: str) -> str:
        if not self.ring:
            raise RuntimeError("No nodes in ring")

        h = self._hash(key)
        idx = bisect.bisect_left(self.sorted_keys, h)

        if idx == len(self.sorted_keys):
            idx = 0

        return self.ring[self.sorted_keys[idx]]
