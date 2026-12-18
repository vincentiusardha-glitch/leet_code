# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2927.Distribute%20Candies%20Among%20Children%20III
from math import comb


class Solution:
    def distributeCandies(self, n: int, limit: int) -> int:
        if n > 3 * limit:
            return 0
        ans = comb(n + 2, 2)
        if n > limit:
            ans -= 3 * comb(n - limit + 1, 2)
        if n - 2 >= 2 * limit:
            ans += 3 * comb(n - 2 * limit, 2)
        return ans

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.distributeCandies(5, 2) == 3
        assert self.distributeCandies(3, 3) == 10
