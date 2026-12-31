# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3766.Minimum%20Operations%20to%20Make%20Binary%20Palindrome
from math import inf
from bisect import bisect_left


p = []
for i in range(1 << 14):
    s = bin(i)[2:]
    if s == s[::-1]:
        p.append(i)


class Solution:
    def minOperations(self, nums: list[int]) -> list[int]:
        ans = []
        for x in nums:
            i = bisect_left(p, x)
            times = inf
            if i < len(p):
                times = min(times, p[i] - x)
            if i >= 1:
                times = min(times, x - p[i - 1])
            ans.append(times)
        return ans

    def run(self):
        # Time Complexity: O(nlog(M))
        # Space Complexity: O(M)

        assert self.minOperations([1, 2, 4]) == [0, 1, 1]
        assert self.minOperations([6, 7, 12]) == [1, 0, 3]
