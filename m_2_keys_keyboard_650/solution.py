# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0600-0699/0650.2%20Keys%20Keyboard
from functools import cache


class Solution:
    def minSteps(self, n: int) -> int:
        @cache
        def dfs(n):
            if n == 1:
                return 0
            i, ans = 2, n
            while i * i <= n:
                if n % i == 0:
                    ans = min(ans, dfs(n // i) + i)
                i += 1
            return ans

        return dfs(n)

    def run(self):
        # Time Complexity: O(n*sqrt(n))
        # Space Complexity: O(n)

        assert self.minSteps(3) == 3
        assert self.minSteps(1) == 0
