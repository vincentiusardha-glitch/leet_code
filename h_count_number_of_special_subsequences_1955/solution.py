# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1955.Count%20Number%20of%20Special%20Subsequences


class Solution:
    def countSpecialSubsequences(self, nums: list[int]) -> int:
        mod = 10**9 + 7
        n = len(nums)
        f = [[0] * 3 for _ in range(n)]
        f[0][0] = nums[0] == 0
        for i in range(1, n):
            if nums[i] == 0:
                f[i][0] = (2 * f[i - 1][0] + 1) % mod
                f[i][1] = f[i - 1][1]
                f[i][2] = f[i - 1][2]
            elif nums[i] == 1:
                f[i][0] = f[i - 1][0]
                f[i][1] = (f[i - 1][0] + 2 * f[i - 1][1]) % mod
                f[i][2] = f[i - 1][2]
            else:
                f[i][0] = f[i - 1][0]
                f[i][1] = f[i - 1][1]
                f[i][2] = (f[i - 1][1] + 2 * f[i - 1][2]) % mod
        return f[n - 1][2]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.countSpecialSubsequences([0, 1, 2, 2]) == 3
        assert self.countSpecialSubsequences([2, 2, 0, 0]) == 0
        assert self.countSpecialSubsequences([0, 1, 2, 0, 1, 2]) == 7
