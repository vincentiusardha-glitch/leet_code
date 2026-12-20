# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0300-0399/0300.Longest%20Increasing%20Subsequence


class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        n = len(nums)
        f = [1] * n
        for i in range(1, n):
            for j in range(i):
                if nums[j] < nums[i]:
                    f[i] = max(f[i], f[j] + 1)
        return max(f)

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.lengthOfLIS([10, 9, 2, 5, 3, 7, 101, 18]) == 4
        assert self.lengthOfLIS([0, 1, 0, 3, 2, 3]) == 4
        assert self.lengthOfLIS([7, 7, 7, 7, 7, 7, 7]) == 1
