# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3404.Count%20Special%20Subsequences
from math import gcd
from collections import defaultdict


class Solution:
    def numberOfSubsequences(self, nums: list[int]) -> int:
        n = len(nums)
        cnt = defaultdict(int)
        for r in range(4, n - 2):
            c = nums[r]
            for s in range(r + 2, n):
                d = nums[s]
                g = gcd(c, d)
                cnt[(d // g, c // g)] += 1
        ans = 0
        for q in range(2, n - 4):
            b = nums[q]
            for p in range(q - 1):
                a = nums[p]
                g = gcd(a, b)
                ans += cnt[(a // g, b // g)]
            c = nums[q + 2]
            for s in range(q + 4, n):
                d = nums[s]
                g = gcd(c, d)
                cnt[(d // g, c // g)] -= 1
        return ans

    def run(self):
        # Time Complexity: O(n^4)
        # Space Complexity: O(1)

        assert self.numberOfSubsequences([1, 2, 3, 4, 3, 6, 1]) == 1
        assert self.numberOfSubsequences([3, 4, 3, 4, 3, 4, 3, 4]) == 3
