# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3645.Maximum%20Total%20from%20Optimal%20Activation%20Order
from collections import defaultdict


class Solution:
    def maxTotal(self, value: list[int], limit: list[int]) -> int:
        g = defaultdict(list)
        for v, lim in zip(value, limit):
            g[lim].append(v)
        ans = 0
        for lim, vs in g.items():
            vs.sort()
            ans += sum(vs[-lim:])
        return ans

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.maxTotal([3, 5, 8], [2, 1, 3]) == 16
        assert self.maxTotal([4, 2, 6], [1, 1, 1]) == 6
        assert self.maxTotal([4, 1, 5, 2], [3, 3, 2, 3]) == 12
