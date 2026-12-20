# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0053.Maximum%20Subarray


class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        ans = f = nums[0]
        for x in nums[1:]:
            f = max(f, 0) + x
            ans = max(ans, f)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
        assert self.maxSubArray([1]) == 1
        assert self.maxSubArray([5, 4, -1, 7, 8]) == 23
