# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3946.Maximum%20Number%20of%20Items%20From%20Sale%20I
from math import inf


class Solution:
    def maximumSaleItems(self, items: list[list[int]], budget: int) -> int:
        f = [0] * (budget + 1)
        mn = inf
        for factor, price in items:
            mn = min(mn, price)
            cnt = sum(factor_j % factor == 0 for factor_j, _ in items)
            for j in range(budget, price - 1, -1):
                f[j] = max(f[j], f[j - price] + cnt)
        return max(x + (budget - i) // mn for i, x in enumerate(f))

    def run(self):
        # Time Complexity: O(n²+n·budget)
        # Space Complexity: O(budget)

        assert self.maximumSaleItems([[6, 2], [2, 6], [3, 4]], 9) == 4
        assert self.maximumSaleItems([[2, 4], [3, 2], [4, 1], [6, 4], [12, 4]], 8) == 10
