# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4100-4199/4127.Maximum%20Billboard%20Revenue
from bisect import bisect_left


class Solution:
    def maxRevenue(
        self, positions: list[int], revenue: list[int], gap: int, boost: int
    ) -> int:
        n = len(positions)
        left = [0] * (n + 1)
        right = [0] * (n + 1)

        for i, pos in enumerate(positions):
            k = bisect_left(positions, pos - gap + 1)
            left[i + 1] = max(left[i], left[k] + revenue[i])

        for i in range(n - 1, -1, -1):
            k = bisect_left(positions, positions[i] + gap)
            right[i] = max(right[i + 1], revenue[i] + right[k])

        ans = left[n]
        for i, pos in enumerate(positions):
            l = bisect_left(positions, pos - gap * 2 + 1)
            r = bisect_left(positions, pos + gap * 2)
            ans = max(ans, left[l] + boost * revenue[i] + right[r])

        return ans

    def run(self):
        # Time Complexity: O(n·log(n))
        # Space Complexity: O(n)

        assert self.maxRevenue([1, 5, 9], [2, 3, 4], 4, 2) == 10
        assert self.maxRevenue([1, 3, 5], [2, 6, 3], 2, 2) == 12
        assert self.maxRevenue([1, 3, 5], [2, 3, 2], 2, 2) == 7
