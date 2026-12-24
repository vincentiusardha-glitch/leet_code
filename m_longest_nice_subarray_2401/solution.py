# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2401.Longest%20Nice%20Subarray


class Solution:
    def longestNiceSubarray(self, nums: list[int]) -> int:
        ans = mask = l = 0
        for r, x in enumerate(nums):
            while mask & x:
                mask ^= nums[l]
                l += 1
            mask |= x
            ans = max(ans, r - l + 1)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.longestNiceSubarray([1, 3, 8, 48, 10]) == 3
        assert self.longestNiceSubarray([3, 1, 5, 11, 13]) == 1
