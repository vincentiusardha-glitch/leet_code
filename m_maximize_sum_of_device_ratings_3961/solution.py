# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3961.Maximize%20Sum%20of%20Device%20Ratings
from math import inf


class Solution:
    def maxRatings(self, units: list[list[int]]) -> int:
        n = len(units[0])
        if n == 1:
            return sum(x[0] for x in units)

        ans = 0
        mn = mn2 = inf
        for x in units:
            x.sort()
            ans += x[1]
            mn2 = min(mn2, x[1])
            mn = min(mn, x[0])
        ans -= mn2 - mn
        return ans

    def run(self):
        # Time Complexity: O(n·m·log(m))
        # Space Complexity: O(m)

        assert self.maxRatings([[1, 3], [2, 2]]) == 4
        assert self.maxRatings([[1, 2, 3], [4, 5, 6]]) == 6
        assert self.maxRatings([[5, 5, 5], [1, 1, 1]]) == 6
