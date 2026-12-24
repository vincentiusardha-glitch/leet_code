# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2221.Find%20Triangular%20Sum%20of%20an%20Array


class Solution:
    def triangularSum(self, nums: list[int]) -> int:
        for k in range(len(nums) - 1, 0, -1):
            for i in range(k):
                nums[i] = (nums[i] + nums[i + 1]) % 10
        return nums[0]

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(1)

        assert self.triangularSum([1, 2, 3, 4, 5]) == 8
        assert self.triangularSum([5]) == 5
