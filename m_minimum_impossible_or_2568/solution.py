# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2568.Minimum%20Impossible%20OR


class Solution:
    def minImpossibleOR(self, nums: list[int]) -> int:
        s = set(nums)
        return next(1 << i for i in range(32) if 1 << i not in s)

    def run(self):
        # Time Complexity: O(n+log(M))
        # Space Complexity: O(n)

        assert self.minImpossibleOR([2, 1]) == 4
        assert self.minImpossibleOR([5, 3, 2]) == 1
