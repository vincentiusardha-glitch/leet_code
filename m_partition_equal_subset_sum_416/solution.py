# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0400-0499/0416.Partition%20Equal%20Subset%20Sum


class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        m, mod = divmod(sum(nums), 2)
        if mod:
            return False
        n = len(nums)
        f = [[False] * (m + 1) for _ in range(n + 1)]
        f[0][0] = True
        for i, x in enumerate(nums, 1):
            for j in range(m + 1):
                f[i][j] = f[i - 1][j] or (j >= x and f[i - 1][j - x])
        return f[n][m]

    def run(self):
        # Time Complexity: O(n*sum)
        # Space Complexity: O(n*sum)

        assert self.canPartition([1, 5, 11, 5]) == True
        assert self.canPartition([1, 2, 3, 5]) == False
