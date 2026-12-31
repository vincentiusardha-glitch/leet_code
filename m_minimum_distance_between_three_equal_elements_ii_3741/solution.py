# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3741.Minimum%20Distance%20Between%20Three%20Equal%20Elements%20II
from math import inf
from collections import defaultdict


class Solution:
    def minimumDistance(self, nums: list[int]) -> int:
        g = defaultdict(list)
        for i, x in enumerate(nums):
            g[x].append(i)
        ans = inf
        for ls in g.values():
            for h in range(len(ls) - 2):
                i, k = ls[h], ls[h + 2]
                ans = min(ans, (k - i) * 2)
        return -1 if ans == inf else ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minimumDistance([1, 2, 1, 1, 3]) == 6
        assert self.minimumDistance([1, 1, 2, 3, 2, 1, 2]) == 8
        assert self.minimumDistance([1]) == -1
