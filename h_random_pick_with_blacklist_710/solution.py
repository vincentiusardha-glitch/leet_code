from random import randrange
from unittest.mock import patch


class Solution:
    def pick(self) -> int:
        index = randrange(self.limit)
        return self.mapping.get(index, index)

    def __init__(self, n: int = 1, blacklist: list[int] | None = None):
        banned = set(blacklist or [])
        self.limit = n - len(banned)
        self.mapping = {}
        high = self.limit
        for x in banned:
            if x < self.limit:
                while high in banned:
                    high += 1
                self.mapping[x] = high
                high += 1

    def run(self):
        # Time Complexity: O(b) initialization, O(1) expected per pick
        # Space Complexity: O(b for b exclusions)
        picker = Solution(3, [0, 2])
        assert picker.pick() == 1
        other = Solution(4, [1])
        with patch(__name__ + ".randrange", side_effect=range(3)):
            values = sorted(other.pick() for _ in range(3))
        assert values == [0, 2, 3]
