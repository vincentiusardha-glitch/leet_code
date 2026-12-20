# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0600-0699/0686.Repeated%20String%20Match
from math import ceil


class Solution:
    def repeatedStringMatch(self, a: str, b: str) -> int:
        m, n = len(a), len(b)
        ans = ceil(n / m)
        t = [a] * ans
        for _ in range(3):
            if b in ''.join(t):
                return ans
            ans += 1
            t.append(a)
        return -1

    def run(self):
        # Time Complexity: O(n*m)
        # Space Complexity: O(n+m)

        assert self.repeatedStringMatch('abcd', 'cdabcdab') == 3
        assert self.repeatedStringMatch('a', 'aa') == 2
