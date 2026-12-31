# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4053.Minimum%20Operations%20to%20Make%20Every%20Element%20Palindromic
from math import inf
from bisect import bisect_left


ps = [[], []]
for i in range(1, 10**5 + 1):
    s = str(i)
    t1 = s[::-1]
    t2 = s[:-1][::-1]
    x = int(s + t1)
    ps[x & 1].append(x)
    y = int(s + t2)
    ps[y & 1].append(y)
for p in ps:
    p.sort()


class Solution:
    def minOperations(self, nums: list[int]) -> int:
        ans = 0
        for x in nums:
            p = ps[x & 1]
            i = bisect_left(p, x)
            t = inf
            if i < len(p):
                t = p[i] - x
            if i:
                t = min(t, x - p[i - 1])
            ans += t // 2
        return ans

    def run(self):
        # Time Complexity: O(M·log(M)+n·log(M))
        # Space Complexity: O(M+n)

        assert self.minOperations([10, 12, 14, 16]) == 9
        assert self.minOperations([9, 10, 11, 10]) == 2
        assert self.minOperations([125]) == 2
