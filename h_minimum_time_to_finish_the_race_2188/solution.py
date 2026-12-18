# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2188.Minimum%20Time%20to%20Finish%20the%20Race
from math import inf


class Solution:
    def minimumFinishTime(
        self, tires: list[list[int]], changeTime: int, numLaps: int
    ) -> int:
        cost = [inf] * 18
        for f, r in tires:
            i, s, t = 1, 0, f
            while t <= changeTime + f:
                s += t
                cost[i] = min(cost[i], s)
                t *= r
                i += 1
        f = [inf] * (numLaps + 1)
        f[0] = -changeTime
        for i in range(1, numLaps + 1):
            for j in range(1, min(18, i + 1)):
                f[i] = min(f[i], f[i - j] + cost[j])
            f[i] += changeTime
        return f[numLaps]

    def run(self):
        # Time Complexity: O(n*m+n^2)
        # Space Complexity: O(n)

        assert self.minimumFinishTime([[2, 3], [3, 4]], 5, 4) == 21
        assert self.minimumFinishTime([[1, 10], [2, 2], [3, 4]], 6, 5) == 25
