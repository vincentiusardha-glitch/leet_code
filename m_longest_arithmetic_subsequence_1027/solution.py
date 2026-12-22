# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1027.Longest%20Arithmetic%20Subsequence


class Solution:
    def longestArithSeqLength(self, nums: list[int]) -> int:
        n = len(nums)
        f = [[1] * 1001 for _ in range(n)]
        ans = 0
        for i in range(1, n):
            for k in range(i):
                j = nums[i] - nums[k] + 500
                f[i][j] = max(f[i][j], f[k][j] + 1)
                ans = max(ans, f[i][j])
        return ans

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n*1001)

        assert self.longestArithSeqLength([3, 6, 9, 12]) == 4
        assert self.longestArithSeqLength([9, 4, 7, 2, 10]) == 3
        assert self.longestArithSeqLength([20, 1, 15, 3, 10, 5, 8]) == 4
