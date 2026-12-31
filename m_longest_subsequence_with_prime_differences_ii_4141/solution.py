# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4100-4199/4141.Longest%20Subsequence%20With%20Prime%20Differences%20II
from math import isqrt


mx = 10**7 + 1
is_prime = [False] * 2 + [True] * (mx - 2)
for i in range(2, isqrt(mx) + 1):
    if is_prime[i]:
        for j in range(i * i, mx, i):
            is_prime[j] = False


class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        n = len(nums)
        f = [1] * n
        ans = 1
        for i, x in enumerate(nums):
            for j, y in enumerate(nums[:i]):
                if is_prime[abs(x - y)]:
                    f[i] = max(f[i], f[j] + 1)
                    ans = max(ans, f[i])
        return ans

    def run(self):
        # Time Complexity: O(M·log(log(M))+n²)
        # Space Complexity: O(M+n)

        assert self.longestGoodSubsequence([1, 4, 6, 10]) == 3
        assert self.longestGoodSubsequence([1, 4, 10, 9, 6]) == 4
