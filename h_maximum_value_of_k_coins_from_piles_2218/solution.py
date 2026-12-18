# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2218.Maximum%20Value%20of%20K%20Coins%20From%20Piles
from itertools import accumulate


class Solution:
    def maxValueOfCoins(self, piles: list[list[int]], k: int) -> int:
        n = len(piles)
        f = [[0] * (k + 1) for _ in range(n + 1)]
        for i, nums in enumerate(piles, 1):
            s = list(accumulate(nums, initial=0))
            for j in range(k + 1):
                for h, w in enumerate(s):
                    if j < h:
                        break
                    f[i][j] = max(f[i][j], f[i - 1][j - h] + w)
        return f[n][k]

    def run(self):
        # Time Complexity: O(n*k^2)
        # Space Complexity: O(n*k)

        assert self.maxValueOfCoins([[1, 100, 3], [7, 8, 9]], 2) == 101
        assert (
            self.maxValueOfCoins(
                [[100], [100], [100], [100], [100], [100], [1, 1, 1, 1, 1, 1, 700]], 7
            )
            == 706
        )
