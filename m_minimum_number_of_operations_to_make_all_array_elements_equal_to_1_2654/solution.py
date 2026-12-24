# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2600-2699/2654.Minimum%20Number%20of%20Operations%20to%20Make%20All%20Array%20Elements%20Equal%20to%201
from math import gcd


class Solution:
    def minOperations(self, nums: list[int]) -> int:
        n = len(nums)
        cnt = nums.count(1)
        if cnt:
            return n - cnt
        mi = n + 1
        for i in range(n):
            g = 0
            for j in range(i, n):
                g = gcd(g, nums[j])
                if g == 1:
                    mi = min(mi, j - i + 1)
        return -1 if mi > n else n - 1 + mi - 1

    def run(self):
        # Time Complexity: O(n(n+log(M)))
        # Space Complexity: O(log(M))

        assert self.minOperations([2, 6, 3, 4]) == 4
        assert self.minOperations([2, 10, 6, 14]) == -1
