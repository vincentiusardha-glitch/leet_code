# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3693.Climbing%20Stairs%20II
from math import inf


class Solution:
    def climbStairs(self, n: int, costs: list[int]) -> int:
        n = len(costs)
        f = [inf] * (n + 1)
        f[0] = 0
        for i, x in enumerate(costs, 1):
            for j in range(i - 3, i):
                if j >= 0:
                    f[i] = min(f[i], f[j] + x + (i - j) ** 2)
        return f[n]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.climbStairs(4, [1, 2, 3, 4]) == 13
        assert self.climbStairs(4, [5, 1, 6, 2]) == 11
        assert self.climbStairs(3, [9, 8, 3]) == 12
