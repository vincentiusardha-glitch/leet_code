# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3599.Partition%20Array%20to%20Minimize%20XOR
from math import inf


min = lambda a, b: a if a < b else b
max = lambda a, b: a if a > b else b


class Solution:
    def minXor(self, nums: list[int], k: int) -> int:
        n = len(nums)
        g = [0] * (n + 1)
        for i, x in enumerate(nums, 1):
            g[i] = g[i - 1] ^ x

        f = [[inf] * (k + 1) for _ in range(n + 1)]
        f[0][0] = 0
        for i in range(1, n + 1):
            for j in range(1, min(i, k) + 1):
                for h in range(j - 1, i):
                    f[i][j] = min(f[i][j], max(f[h][j - 1], g[i] ^ g[h]))
        return f[n][k]

    def run(self):
        # Time Complexity: O(n^2k)
        # Space Complexity: O(nk)

        assert self.minXor([1, 2, 3], 2) == 1
        assert self.minXor([2, 3, 3, 2], 3) == 2
        assert self.minXor([1, 1, 2, 3, 1], 2) == 0
