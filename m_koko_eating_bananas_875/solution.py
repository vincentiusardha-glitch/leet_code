# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0875.Koko%20Eating%20Bananas
from bisect import bisect_left


class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        def check(k: int) -> bool:
            return sum((x + k - 1) // k for x in piles) <= h

        return 1 + bisect_left(range(1, max(piles) + 1), True, key=check)

    def run(self):
        # Time Complexity: O(n*log(max_pile))
        # Space Complexity: O(1)

        assert self.minEatingSpeed([3, 6, 7, 11], 8) == 4
        assert self.minEatingSpeed([30, 11, 23, 4, 20], 5) == 30
        assert self.minEatingSpeed([30, 11, 23, 4, 20], 6) == 23
