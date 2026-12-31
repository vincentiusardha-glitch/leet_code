# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3727.Maximum%20Alternating%20Sum%20of%20Squares


class Solution:
    def maxAlternatingSum(self, nums: list[int]) -> int:
        nums = [x * x for x in nums]
        nums.sort()
        ans, m = 0, len(nums) >> 1
        for i, x in enumerate(nums):
            ans += -x if i < m else x
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(log(n))

        assert self.maxAlternatingSum([1, 2, 3]) == 12
        assert self.maxAlternatingSum([1, -1, 2, -2, 3, -3]) == 16
