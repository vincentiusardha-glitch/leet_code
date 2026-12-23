# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1749.Maximum%20Absolute%20Sum%20of%20Any%20Subarray


class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        f = g = 0
        ans = 0
        for x in nums:
            f = max(f, 0) + x
            g = min(g, 0) + x
            ans = max(ans, f, abs(g))
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxAbsoluteSum([1, -3, 2, 3, -4]) == 5
        assert self.maxAbsoluteSum([2, -5, 1, -4, 3, -2]) == 8
