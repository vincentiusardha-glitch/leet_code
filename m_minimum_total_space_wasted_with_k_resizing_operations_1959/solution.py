# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1959.Minimum%20Total%20Space%20Wasted%20With%20K%20Resizing%20Operations
from math import inf


class Solution:
    def minSpaceWastedKResizing(self, nums: list[int], k: int) -> int:
        k += 1
        n = len(nums)
        g = [[0] * n for _ in range(n)]
        for i in range(n):
            s = mx = 0
            for j in range(i, n):
                s += nums[j]
                mx = max(mx, nums[j])
                g[i][j] = mx * (j - i + 1) - s
        f = [[inf] * (k + 1) for _ in range(n + 1)]
        f[0][0] = 0
        for i in range(1, n + 1):
            for j in range(1, k + 1):
                for h in range(i):
                    f[i][j] = min(f[i][j], f[h][j - 1] + g[h][i - 1])
        return f[-1][-1]

    def run(self):
        # Time Complexity: O(n^2k)
        # Space Complexity: O(n(n+k))

        assert self.minSpaceWastedKResizing([10, 20], 0) == 10
        assert self.minSpaceWastedKResizing([10, 20, 30], 1) == 10
        assert self.minSpaceWastedKResizing([10, 20, 15, 30, 20], 2) == 15
