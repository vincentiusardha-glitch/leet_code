# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2786.Visit%20Array%20Positions%20to%20Maximize%20Score
from math import inf


class Solution:
    def maxScore(self, nums: list[int], x: int) -> int:
        f = [-inf] * 2
        f[nums[0] & 1] = nums[0]
        for v in nums[1:]:
            f[v & 1] = max(f[v & 1], f[v & 1 ^ 1] - x) + v
        return max(f)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxScore([2, 3, 6, 1, 9, 2], 5) == 13
        assert self.maxScore([2, 4, 6, 8], 3) == 20
