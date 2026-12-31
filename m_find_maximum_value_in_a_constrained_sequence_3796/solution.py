# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3796.Find%20Maximum%20Value%20in%20a%20Constrained%20Sequence
from math import inf


class Solution:
    def findMaxVal(self, n: int, restrictions: list[list[int]], diff: list[int]) -> int:
        a = [0] + [inf] * (n - 1)
        for i, bound in restrictions:
            a[i] = bound
        for i, d in enumerate(diff):
            a[i + 1] = min(a[i + 1], a[i] + d)
        for i in range(n - 2, -1, -1):
            a[i] = min(a[i], a[i + 1] + diff[i])
        return max(a)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.findMaxVal(10, [[3, 1], [8, 1]], [2, 2, 3, 1, 4, 5, 1, 1, 2]) == 6
        assert self.findMaxVal(8, [[3, 2]], [3, 5, 2, 4, 2, 3, 1]) == 12
