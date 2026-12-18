# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1755.Closest%20Subsequence%20Sum
from math import inf
from typing import Set
from bisect import bisect_left


class Solution:
    def minAbsDifference(self, nums: list[int], goal: int) -> int:
        n = len(nums)
        left = set()
        right = set()

        self.getSubSeqSum(0, 0, nums[: n // 2], left)
        self.getSubSeqSum(0, 0, nums[n // 2 :], right)

        result = inf
        right = sorted(right)
        rl = len(right)

        for l in left:
            remaining = goal - l
            idx = bisect_left(right, remaining)

            if idx < rl:
                result = min(result, abs(remaining - right[idx]))

            if idx > 0:
                result = min(result, abs(remaining - right[idx - 1]))

        return result

    def getSubSeqSum(self, i: int, curr: int, arr: list[int], result: Set[int]):
        if i == len(arr):
            result.add(curr)
            return

        self.getSubSeqSum(i + 1, curr, arr, result)
        self.getSubSeqSum(i + 1, curr + arr[i], arr, result)

    def run(self):
        # Time Complexity: O(n*2^(n/2))
        # Space Complexity: O(2^(n/2))

        assert self.minAbsDifference([5, -7, 3, 5], 6) == 0
        assert self.minAbsDifference([7, -9, 15, -2], -5) == 1
        assert self.minAbsDifference([1, 2, 3], -7) == 7
