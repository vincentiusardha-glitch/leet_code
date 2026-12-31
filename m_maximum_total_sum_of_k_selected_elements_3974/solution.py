# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3974.Maximum%20Total%20Sum%20of%20K%20Selected%20Elements


class Solution:
    def maxSum(self, nums: list[int], k: int, mul: int) -> int:
        nums.sort()
        n = len(nums)
        ans = 0
        for i in range(n - 1, n - 1 - k, -1):
            ans += nums[i] * max(1, mul)
            mul -= 1
        return ans

    def run(self):
        # Time Complexity: O(n·log(n))
        # Space Complexity: O(n)

        assert self.maxSum([6, 1, 2, 9], 3, 2) == 26
        assert self.maxSum([3, 7, 5, 2], 2, 4) == 43
        assert self.maxSum([4, 4], 1, 1) == 4
