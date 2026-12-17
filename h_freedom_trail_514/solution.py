from collections import Counter, defaultdict, deque


class Solution:
    def findRotateSteps(self, ring: str, key: str) -> int:
        positions = defaultdict(list)
        for i, c in enumerate(ring):
            positions[c].append(i)
        cost = {0: 0}
        for c in key:
            following = {}
            for j in positions[c]:
                following[j] = 1 + min(
                    value + min(abs(i - j), len(ring) - abs(i - j))
                    for i, value in cost.items()
                )
            cost = following
        return min(cost.values())

    def run(self):
        # Time Complexity: O(len(key) * len(ring)^2)
        # Space Complexity: O(len(ring))

        assert self.findRotateSteps("godding", "gd") == 4
        assert self.findRotateSteps("abc", "c") == 2
        assert self.findRotateSteps("aaa", "aa") == 2
