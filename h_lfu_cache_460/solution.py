from collections import OrderedDict, defaultdict


class LFUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.values = {}
        self.frequency = {}
        self.groups = defaultdict(OrderedDict)
        self.minimum = 0

    def _touch(self, key: int) -> None:
        freq = self.frequency[key]
        del self.groups[freq][key]
        if not self.groups[freq]:
            del self.groups[freq]
            if freq == self.minimum:
                self.minimum += 1
        self.frequency[key] += 1
        self.groups[freq + 1][key] = None

    def get(self, key: int) -> int:
        if key not in self.values:
            return -1
        self._touch(key)
        return self.values[key]

    def put(self, key: int, value: int) -> None:
        if not self.capacity:
            return
        if key in self.values:
            self._touch(key)
            self.values[key] = value
            return
        if len(self.values) == self.capacity:
            group = self.groups[self.minimum]
            victim, _ = group.popitem(last=False)
            if not group:
                del self.groups[self.minimum]
            del self.values[victim]
            del self.frequency[victim]
        self.minimum = 1
        self.values[key] = value
        self.frequency[key] = 1
        self.groups[1][key] = None


class Solution:
    def run(self):
        # Time Complexity: O(1) expected per operation
        # Space Complexity: O(capacity)
        cache = LFUCache(2)
        cache.put(1, 1)
        cache.put(2, 2)
        assert cache.get(1) == 1
        cache.put(3, 3)
        assert cache.get(2) == -1
        assert cache.get(3) == 3
        cache.put(4, 4)
        assert cache.get(1) == -1
        cache.put(4, 40)
        single = LFUCache(1)
        single.put(1, 1)
        single.put(2, 2)
        assert cache.get(4) == 40
        assert cache.get(3) == 3
        assert single.get(2) == 2
