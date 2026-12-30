# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3300-3399/3316.Find%20Maximum%20Removals%20From%20Source%20String
from math import inf


class Solution:
    def maxRemovals(self, source: str, pattern: str, targetIndices: list[int]) -> int:
        m, n = len(source), len(pattern)
        f = [[-inf] * (n + 1) for _ in range(m + 1)]
        f[0][0] = 0
        s = set(targetIndices)
        for i, c in enumerate(source, 1):
            for j in range(n + 1):
                f[i][j] = f[i - 1][j] + int((i - 1) in s)
                if j and c == pattern[j - 1]:
                    f[i][j] = max(f[i][j], f[i - 1][j - 1])
        return f[m][n]

    def run(self):
        # Time Complexity: O(mn)
        # Space Complexity: O(mn)

        assert self.maxRemovals('abbaa', 'aba', [0, 1, 2]) == 1
        assert self.maxRemovals('bcda', 'd', [0, 3]) == 2
        assert self.maxRemovals('dda', 'dda', [0, 1, 2]) == 0
        assert self.maxRemovals('yeyeykyded', 'yeyyd', [0, 2, 3, 4]) == 2
