# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2300.Successful%20Pairs%20of%20Spells%20and%20Potions
from bisect import bisect_left


class Solution:
    def successfulPairs(
        self, spells: list[int], potions: list[int], success: int
    ) -> list[int]:
        potions.sort()
        m = len(potions)
        return [m - bisect_left(potions, success / v) for v in spells]

    def run(self):
        # Time Complexity: O((m+n)*log(m+1))
        # Space Complexity: O(m+n)

        assert self.successfulPairs([5, 1, 3], [1, 2, 3, 4, 5], 7) == [4, 0, 3]
        assert self.successfulPairs([3, 1, 2], [8, 5, 8], 16) == [2, 0, 2]
