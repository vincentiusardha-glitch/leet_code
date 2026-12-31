# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3702.Longest%20Subsequence%20With%20Non-Zero%20Bitwise%20XOR


class Solution:
    def longestSubsequence(self, nums: list[int]) -> int:
        n = len(nums)
        xor = cnt0 = 0
        for x in nums:
            xor ^= x
            cnt0 += int(x == 0)
        if xor:
            return n
        if cnt0 == n:
            return 0
        return n - 1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.longestSubsequence([1, 2, 3]) == 2
        assert self.longestSubsequence([2, 3, 4]) == 3
