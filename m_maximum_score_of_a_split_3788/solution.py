# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3788.Maximum%20Score%20of%20a%20Split
from math import inf


class Solution:
    def maximumScore(self, nums: list[int]) -> int:
        n = len(nums)
        suf = [nums[-1]] * n
        for i in range(n - 2, -1, -1):
            suf[i] = min(nums[i], suf[i + 1])
        ans = -inf
        pre = 0
        for i in range(n - 1):
            pre += nums[i]
            ans = max(ans, pre - suf[i + 1])
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maximumScore([10, -1, 3, -4, -5]) == 17
        assert self.maximumScore([-7, -5, 3]) == -2
        assert self.maximumScore([1, 1]) == 0
