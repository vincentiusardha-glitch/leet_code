# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2260.Minimum%20Consecutive%20Cards%20to%20Pick%20Up
from math import inf


class Solution:
    def minimumCardPickup(self, cards: list[int]) -> int:
        last = {}
        ans = inf
        for i, x in enumerate(cards):
            if x in last:
                ans = min(ans, i - last[x] + 1)
            last[x] = i
        return -1 if ans == inf else ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minimumCardPickup([3, 4, 2, 3, 4, 7]) == 4
        assert self.minimumCardPickup([1, 0, 5, 3]) == -1
