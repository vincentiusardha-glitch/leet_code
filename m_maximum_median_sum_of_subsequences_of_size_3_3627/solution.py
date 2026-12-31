# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3627.Maximum%20Median%20Sum%20of%20Subsequences%20of%20Size%203


class Solution:
    def maximumMedianSum(self, nums: list[int]) -> int:
        nums.sort()
        return sum(nums[len(nums) // 3 :: 2])

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(log(n))

        assert self.maximumMedianSum([2, 1, 3, 2, 1, 3]) == 5
        assert self.maximumMedianSum([1, 1, 10, 10, 10, 10]) == 20
