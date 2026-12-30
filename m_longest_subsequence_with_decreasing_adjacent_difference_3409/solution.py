# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3409.Longest%20Subsequence%20With%20Decreasing%20Adjacent%20Difference


class Solution:
    def longestSubsequence(self, nums: list[int]) -> int:
        limit = max(nums)
        dp = {}
        for x in nums:
            best = dp.get(x, [1] * limit)[:]
            for y, row in dp.items():
                d = abs(x - y)
                best[d] = max(best[d], row[d] + 1)
            for i in range(limit - 2, -1, -1):
                best[i] = max(best[i], best[i + 1])
            dp[x] = best
        return max(row[0] for row in dp.values())

    def run(self):
        # Time Complexity: O(n*M)
        # Space Complexity: O(M^2)

        assert self.longestSubsequence([16, 6, 3]) == 3
        assert self.longestSubsequence([6, 5, 3, 4, 2, 1]) == 4
        assert self.longestSubsequence([10, 20, 10, 19, 10, 20]) == 5
