# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1911.Maximum%20Alternating%20Subsequence%20Sum


class Solution:
    def maxAlternatingSum(self, nums: list[int]) -> int:
        n = len(nums)
        f = [0] * (n + 1)
        g = [0] * (n + 1)
        for i, x in enumerate(nums, 1):
            f[i] = max(g[i - 1] - x, f[i - 1])
            g[i] = max(f[i - 1] + x, g[i - 1])
        return max(f[n], g[n])

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxAlternatingSum([4, 2, 5, 3]) == 7
        assert self.maxAlternatingSum([5, 6, 7, 8]) == 8
        assert self.maxAlternatingSum([6, 2, 1, 2, 4, 5]) == 10
