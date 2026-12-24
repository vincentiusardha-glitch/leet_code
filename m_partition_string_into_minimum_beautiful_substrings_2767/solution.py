# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2767.Partition%20String%20Into%20Minimum%20Beautiful%20Substrings
from math import inf
from functools import cache


class Solution:
    def minimumBeautifulSubstrings(self, s: str) -> int:
        @cache
        def dfs(i: int) -> int:
            if i >= n:
                return 0
            if s[i] == "0":
                return inf
            x = 0
            ans = inf
            for j in range(i, n):
                x = x << 1 | int(s[j])
                if x in ss:
                    ans = min(ans, 1 + dfs(j + 1))
            return ans

        n = len(s)
        x = 1
        ss = {x}
        for i in range(n):
            x *= 5
            ss.add(x)
        ans = dfs(0)
        return -1 if ans == inf else ans

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.minimumBeautifulSubstrings('1011') == 2
        assert self.minimumBeautifulSubstrings('111') == 3
        assert self.minimumBeautifulSubstrings('0') == -1
