# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2909.Minimum%20Sum%20of%20Mountain%20Triplets%20II
from math import inf


class Solution:
    def minimumSum(self, nums: list[int]) -> int:
        n = len(nums)
        right = [inf] * (n + 1)
        for i in range(n - 1, -1, -1):
            right[i] = min(right[i + 1], nums[i])
        ans = left = inf
        for i, x in enumerate(nums):
            if left < x and right[i + 1] < x:
                ans = min(ans, left + x + right[i + 1])
            left = min(left, x)
        return -1 if ans == inf else ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minimumSum([8, 6, 1, 5, 3]) == 9
        assert self.minimumSum([5, 4, 8, 7, 10, 2]) == 13
        assert self.minimumSum([6, 5, 4, 3, 4, 5]) == -1
