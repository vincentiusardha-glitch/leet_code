# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2289.Steps%20to%20Make%20Array%20Non-decreasing


class Solution:
    def totalSteps(self, nums: list[int]) -> int:
        stk = []
        ans, n = 0, len(nums)
        dp = [0] * n
        for i in range(n - 1, -1, -1):
            while stk and nums[i] > nums[stk[-1]]:
                dp[i] = max(dp[i] + 1, dp[stk.pop()])
            stk.append(i)
        return max(dp)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.totalSteps([5, 3, 4, 4, 7, 3, 6, 11, 8, 5, 11]) == 3
        assert self.totalSteps([4, 5, 7, 7, 13]) == 0
