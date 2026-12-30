# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3143.Maximum%20Points%20Inside%20the%20Square
from collections import defaultdict


class Solution:
    def maxPointsInsideSquare(self, points: list[list[int]], s: str) -> int:
        g = defaultdict(list)
        for i, (x, y) in enumerate(points):
            g[max(abs(x), abs(y))].append(i)
        vis = set()
        ans = 0
        for d in sorted(g):
            idx = g[d]
            for i in idx:
                if s[i] in vis:
                    return ans
                vis.add(s[i])
            ans += len(idx)
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.maxPointsInsideSquare([[2, 2], [-1, -2], [-4, 4], [-3, 1], [3, -3]], 'abdca') == 2
        assert self.maxPointsInsideSquare([[1, 1], [-2, -2], [-2, 2]], 'abb') == 1
        assert self.maxPointsInsideSquare([[1, 1], [-1, -1], [2, -2]], 'ccd') == 0
