# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1340.Jump%20Game%20V
from functools import cache


class Solution:
    def maxJumps(self, arr: list[int], d: int) -> int:
        @cache
        def dfs(i):
            ans = 1
            for j in range(i - 1, -1, -1):
                if i - j > d or arr[j] >= arr[i]:
                    break
                ans = max(ans, 1 + dfs(j))
            for j in range(i + 1, n):
                if j - i > d or arr[j] >= arr[i]:
                    break
                ans = max(ans, 1 + dfs(j))
            return ans

        n = len(arr)
        return max(dfs(i) for i in range(n))

    def run(self):
        # Time Complexity: O(n*d)
        # Space Complexity: O(n)

        assert self.maxJumps([6, 4, 14, 6, 8, 13, 9, 7, 10, 6, 12], 2) == 4
        assert self.maxJumps([3, 3, 3, 3, 3], 3) == 1
        assert self.maxJumps([7, 6, 5, 4, 3, 2, 1], 1) == 7
