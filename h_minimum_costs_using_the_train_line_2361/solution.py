# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2361.Minimum%20Costs%20Using%20the%20Train%20Line
from math import inf


class Solution:
    def minimumCosts(
        self, regular: list[int], express: list[int], expressCost: int
    ) -> list[int]:
        n = len(regular)
        f = [0] * (n + 1)
        g = [inf] * (n + 1)
        cost = [0] * n
        for i, (a, b) in enumerate(zip(regular, express), 1):
            f[i] = min(f[i - 1] + a, g[i - 1] + a)
            g[i] = min(f[i - 1] + expressCost + b, g[i - 1] + b)
            cost[i - 1] = min(f[i], g[i])
        return cost

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minimumCosts([1, 6, 9, 5], [5, 2, 3, 10], 8) == [1, 7, 14, 19]
        assert self.minimumCosts([11, 5, 13], [7, 10, 6], 3) == [10, 15, 24]
