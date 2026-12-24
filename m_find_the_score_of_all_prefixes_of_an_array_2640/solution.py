# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2600-2699/2640.Find%20the%20Score%20of%20All%20Prefixes%20of%20an%20Array


class Solution:
    def findPrefixScore(self, nums: list[int]) -> list[int]:
        n = len(nums)
        ans = [0] * n
        mx = 0
        for i, x in enumerate(nums):
            mx = max(mx, x)
            ans[i] = x + mx + (0 if i == 0 else ans[i - 1])
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.findPrefixScore([2, 3, 7, 5, 10]) == [4, 10, 24, 36, 56]
        assert self.findPrefixScore([1, 1, 2, 4, 8, 16]) == [2, 4, 8, 16, 32, 64]
