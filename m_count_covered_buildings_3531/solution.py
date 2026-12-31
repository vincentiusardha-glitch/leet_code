# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3531.Count%20Covered%20Buildings
from collections import defaultdict


class Solution:
    def countCoveredBuildings(self, n: int, buildings: list[list[int]]) -> int:
        g1 = defaultdict(list)
        g2 = defaultdict(list)
        for x, y in buildings:
            g1[x].append(y)
            g2[y].append(x)
        for x in g1:
            g1[x].sort()
        for y in g2:
            g2[y].sort()
        ans = 0
        for x, y in buildings:
            l1 = g1[x]
            l2 = g2[y]
            if l2[0] < x < l2[-1] and l1[0] < y < l1[-1]:
                ans += 1
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.countCoveredBuildings(3, [[1, 2], [2, 2], [3, 2], [2, 1], [2, 3]]) == 1
        assert self.countCoveredBuildings(3, [[1, 1], [1, 2], [2, 1], [2, 2]]) == 0
        assert self.countCoveredBuildings(5, [[1, 3], [3, 2], [3, 3], [3, 5], [5, 3]]) == 1
