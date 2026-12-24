# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2800-2899/2844.Minimum%20Operations%20to%20Make%20a%20Special%20Number
from functools import cache


class Solution:
    def minimumOperations(self, num: str) -> int:
        @cache
        def dfs(i: int, k: int) -> int:
            if i == n:
                return 0 if k == 0 else n
            ans = dfs(i + 1, k) + 1
            ans = min(ans, dfs(i + 1, (k * 10 + int(num[i])) % 25))
            return ans

        n = len(num)
        return dfs(0, 0)

    def run(self):
        # Time Complexity: O(25n)
        # Space Complexity: O(25n)

        assert self.minimumOperations('2245047') == 2
        assert self.minimumOperations('2908305') == 3
        assert self.minimumOperations('10') == 1
