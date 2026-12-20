# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0400-0499/0477.Total%20Hamming%20Distance


class Solution:
    def totalHammingDistance(self, nums: list[int]) -> int:
        ans, n = 0, len(nums)
        for i in range(32):
            a = sum(x >> i & 1 for x in nums)
            b = n - a
            ans += a * b
        return ans

    def run(self):
        # Time Complexity: O(32*n)
        # Space Complexity: O(1)

        assert self.totalHammingDistance([4, 14, 2]) == 6
        assert self.totalHammingDistance([4, 14, 4]) == 4
