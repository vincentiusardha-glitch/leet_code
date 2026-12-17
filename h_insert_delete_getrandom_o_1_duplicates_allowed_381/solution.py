from random import choice


class RandomizedCollection:
    def __init__(self):
        self.values = []
        self.indices = {}

    def insert(self, val: int) -> bool:
        fresh = val not in self.indices
        self.indices.setdefault(val, set()).add(len(self.values))
        self.values.append(val)
        return fresh

    def remove(self, val: int) -> bool:
        if val not in self.indices:
            return False
        i = self.indices[val].pop()
        last = self.values.pop()
        if i < len(self.values):
            self.values[i] = last
            self.indices[last].remove(len(self.values))
            self.indices[last].add(i)
        if not self.indices[val]:
            del self.indices[val]
        return True

    def getRandom(self) -> int:
        return choice(self.values)


class Solution:
    def run(self):
        # Time Complexity: O(1) expected per operation
        # Space Complexity: O(n)
        items = RandomizedCollection()
        assert items.insert(4) == True
        assert items.insert(4) == False
        assert items.remove(4) == True
        assert items.getRandom() == 4
        assert items.insert(7) == True
        assert items.remove(4) == True
        assert items.remove(4) == False
        assert items.getRandom() == 7
