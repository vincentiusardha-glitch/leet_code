# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1465.Maximum%20Area%20of%20a%20Piece%20of%20Cake%20After%20Horizontal%20and%20Vertical%20Cuts
from itertools import pairwise


class Solution:
    def maxArea(
        self, h: int, w: int, horizontalCuts: list[int], verticalCuts: list[int]
    ) -> int:
        horizontalCuts.extend([0, h])
        verticalCuts.extend([0, w])
        horizontalCuts.sort()
        verticalCuts.sort()
        x = max(b - a for a, b in pairwise(horizontalCuts))
        y = max(b - a for a, b in pairwise(verticalCuts))
        return (x * y) % (10**9 + 7)

    def run(self):
        # Time Complexity: O(mlog(m)+nlog(n))
        # Space Complexity: O(log(m)+log(n))

        assert self.maxArea(5, 4, [1, 2, 4], [1, 3]) == 4
        assert self.maxArea(5, 4, [3, 1], [1]) == 6
        assert self.maxArea(5, 4, [3], [3]) == 9
