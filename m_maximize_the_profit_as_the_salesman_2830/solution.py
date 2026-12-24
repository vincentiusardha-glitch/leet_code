# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2800-2899/2830.Maximize%20the%20Profit%20as%20the%20Salesman
from bisect import bisect_left


class Solution:
    def maximizeTheProfit(self, n: int, offers: list[list[int]]) -> int:
        offers.sort(key=lambda x: x[1])
        f = [0] * (len(offers) + 1)
        g = [x[1] for x in offers]
        for i, (s, _, v) in enumerate(offers, 1):
            j = bisect_left(g, s)
            f[i] = max(f[i - 1], f[j] + v)
        return f[-1]

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.maximizeTheProfit(5, [[0, 0, 1], [0, 2, 2], [1, 3, 2]]) == 3
        assert self.maximizeTheProfit(5, [[0, 0, 1], [0, 2, 10], [1, 3, 2]]) == 10
