# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2941.Maximum%20GCD-Sum%20of%20a%20Subarray
from math import gcd
from itertools import accumulate


class Solution:
    def maxGcdSum(self, nums: list[int], k: int) -> int:
        s = list(accumulate(nums, initial=0))
        f = []
        ans = 0
        for i, v in enumerate(nums):
            g = []
            for j, x in f:
                y = gcd(x, v)
                if not g or g[-1][1] != y:
                    g.append((j, y))
            f = g
            f.append((i, v))
            for j, x in f:
                if i - j + 1 >= k:
                    ans = max(ans, (s[i + 1] - s[j]) * x)
        return ans

    def run(self):
        # Time Complexity: O(n* log ^2(V))
        # Space Complexity: O(n)

        assert self.maxGcdSum([2, 1, 4, 4, 4, 2], 2) == 48
        assert self.maxGcdSum([7, 3, 9, 4], 1) == 81
