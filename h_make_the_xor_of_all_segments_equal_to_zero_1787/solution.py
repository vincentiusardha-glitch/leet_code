# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1787.Make%20the%20XOR%20of%20All%20Segments%20Equal%20to%20Zero
from math import inf
from collections import Counter


class Solution:
    def minChanges(self, nums: list[int], k: int) -> int:
        n = 1 << 10
        cnt = [Counter() for _ in range(k)]
        size = [0] * k
        for i, v in enumerate(nums):
            cnt[i % k][v] += 1
            size[i % k] += 1
        f = [inf] * n
        f[0] = 0
        for i in range(k):
            g = [min(f) + size[i]] * n
            for j in range(n):
                for v, c in cnt[i].items():
                    g[j] = min(g[j], f[j ^ v] + size[i] - c)
            f = g
        return f[0]

    def run(self):
        # Time Complexity: O(n*1024)
        # Space Complexity: O(n*1024)

        assert self.minChanges([1, 2, 0, 3, 0], 1) == 3
        assert self.minChanges([3, 4, 5, 2, 1, 7, 3, 4, 7], 3) == 3
        assert self.minChanges([1, 2, 4, 1, 2, 5, 1, 2, 6], 3) == 3
