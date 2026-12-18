# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2272.Substring%20With%20Largest%20Variance
from string import ascii_lowercase
from math import inf
from itertools import permutations


class Solution:
    def largestVariance(self, s: str) -> int:
        ans = 0
        for a, b in permutations(ascii_lowercase, 2):
            if a == b:
                continue
            f = [0, -inf]
            for c in s:
                if c == a:
                    f[0], f[1] = f[0] + 1, f[1] + 1
                elif c == b:
                    f[1] = max(f[1] - 1, f[0] - 1)
                    f[0] = 0
                if ans < f[1]:
                    ans = f[1]
        return ans

    def run(self):
        # Time Complexity: O(26*n)
        # Space Complexity: O(26)

        assert self.largestVariance("aababbb") == 3
        assert self.largestVariance("abcde") == 0
