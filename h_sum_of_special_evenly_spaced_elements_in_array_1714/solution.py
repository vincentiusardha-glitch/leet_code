# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1714.Sum%20Of%20Special%20Evenly-Spaced%20Elements%20In%20Array
from math import sqrt


class Solution:
    def solve(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        mod = 10**9 + 7
        n = len(nums)
        m = int(sqrt(n))
        suf = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(1, m + 1):
            for j in range(n - 1, -1, -1):
                suf[i][j] = suf[i][min(n, j + i)] + nums[j]
        ans = []
        for x, y in queries:
            if y <= m:
                ans.append(suf[y][x] % mod)
            else:
                ans.append(sum(nums[x::y]) % mod)
        return ans

    def run(self):
        # Time Complexity: O(n*sqrt(n)+q)
        # Space Complexity: O(n*sqrt(n))

        assert self.solve([0, 1, 2, 3, 4, 5, 6, 7], [[0, 3], [5, 1], [4, 2]]) == [
            9,
            18,
            10,
        ]
        assert self.solve([100, 200, 101, 201, 102, 202, 103, 203], [[0, 7]]) == [303]
