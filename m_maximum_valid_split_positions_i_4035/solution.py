# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4035.Maximum%20Valid%20Split%20Positions%20I
from math import gcd
from itertools import accumulate


class Solution:
    def maxValidSplits(self, nums: list[int]) -> int:
        def calc(arr: list[int]) -> int:
            m = len(arr)
            pre = list(accumulate(arr, gcd))
            suf = list(accumulate(arr[::-1], gcd))[::-1]
            return sum(pre[i] == suf[i + 1] for i in range(m - 1))

        ans = calc(nums)
        for i in range(len(nums)):
            ans = max(ans, calc(nums[:i] + nums[i + 1 :]))
        return ans

    def run(self):
        # Time Complexity: O(n²·log(M))
        # Space Complexity: O(n)

        assert self.maxValidSplits([10, 30, 15, 10]) == 2
        assert self.maxValidSplits([2, 10, 14]) == 1
        assert self.maxValidSplits([2, 4]) == 0
