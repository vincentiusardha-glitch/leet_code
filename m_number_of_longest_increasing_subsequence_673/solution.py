# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0600-0699/0673.Number%20of%20Longest%20Increasing%20Subsequence


class Solution:
    def findNumberOfLIS(self, nums: list[int]) -> int:
        n = len(nums)
        f = [1] * n
        cnt = [1] * n
        mx = 0
        for i in range(n):
            for j in range(i):
                if nums[j] < nums[i]:
                    if f[i] < f[j] + 1:
                        f[i] = f[j] + 1
                        cnt[i] = cnt[j]
                    elif f[i] == f[j] + 1:
                        cnt[i] += cnt[j]
            if mx < f[i]:
                mx = f[i]
                ans = cnt[i]
            elif mx == f[i]:
                ans += cnt[i]
        return ans

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.findNumberOfLIS([1, 3, 5, 4, 7]) == 2
        assert self.findNumberOfLIS([2, 2, 2, 2, 2]) == 5
