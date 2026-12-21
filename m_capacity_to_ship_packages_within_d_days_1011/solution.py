# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1011.Capacity%20To%20Ship%20Packages%20Within%20D%20Days
from bisect import bisect_left


class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        def check(mx):
            ws, cnt = 0, 1
            for w in weights:
                ws += w
                if ws > mx:
                    cnt += 1
                    ws = w
            return cnt <= days

        left, right = max(weights), sum(weights) + 1
        return left + bisect_left(range(left, right), True, key=check)

    def run(self):
        # Time Complexity: O(n*log(sum))
        # Space Complexity: O(1)

        assert self.shipWithinDays([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5) == 15
        assert self.shipWithinDays([3, 2, 2, 4, 1, 4], 3) == 6
        assert self.shipWithinDays([1, 2, 3, 1, 1], 4) == 3
