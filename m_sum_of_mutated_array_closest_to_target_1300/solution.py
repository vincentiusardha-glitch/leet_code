# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1300.Sum%20of%20Mutated%20Array%20Closest%20to%20Target
from math import inf
from itertools import accumulate
from bisect import bisect_right


class Solution:
    def findBestValue(self, arr: list[int], target: int) -> int:
        arr.sort()
        s = list(accumulate(arr, initial=0))
        ans, diff = 0, inf
        for value in range(max(arr) + 1):
            i = bisect_right(arr, value)
            d = abs(s[i] + (len(arr) - i) * value - target)
            if diff > d:
                diff = d
                ans = value
        return ans

    def run(self):
        # Time Complexity: O(n*log(n)+M*log(n))
        # Space Complexity: O(n)

        assert self.findBestValue([4, 9, 3], 10) == 3
        assert self.findBestValue([2, 3, 5], 10) == 5
        assert self.findBestValue([60864, 25176, 27249, 21296, 20204], 56803) == 11361
