# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2915.Length%20of%20the%20Longest%20Subsequence%20That%20Sums%20to%20Target
from math import inf


class Solution:
    def lengthOfLongestSubsequence(self, nums: list[int], target: int) -> int:
        n = len(nums)
        f = [[-inf] * (target + 1) for _ in range(n + 1)]
        f[0][0] = 0
        for i, x in enumerate(nums, 1):
            for j in range(target + 1):
                f[i][j] = f[i - 1][j]
                if j >= x:
                    f[i][j] = max(f[i][j], f[i - 1][j - x] + 1)
        return -1 if f[n][target] <= 0 else f[n][target]

    def run(self):
        # Time Complexity: O(ntarget)
        # Space Complexity: O(ntarget)

        assert self.lengthOfLongestSubsequence([1, 2, 3, 4, 5], 9) == 3
        assert self.lengthOfLongestSubsequence([4, 1, 3, 2, 1, 5], 7) == 4
        assert self.lengthOfLongestSubsequence([1, 1, 5, 4, 5], 3) == -1
