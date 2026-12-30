# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3755.Find%20Maximum%20Balanced%20XOR%20Subarray%20Length


class Solution:
    def maxBalancedSubarray(self, nums: list[int]) -> int:
        d = {(0, 0): -1}
        a = b = 0
        ans = 0
        for i, x in enumerate(nums):
            a ^= x
            b += 1 if x % 2 == 0 else -1
            if (a, b) in d:
                ans = max(ans, i - d[(a, b)])
            else:
                d[(a, b)] = i
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maxBalancedSubarray([3, 1, 3, 2, 0]) == 4
        assert self.maxBalancedSubarray([3, 2, 8, 5, 4, 14, 9, 15]) == 8
        assert self.maxBalancedSubarray([0]) == 0
