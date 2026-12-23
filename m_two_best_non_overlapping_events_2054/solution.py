# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2054.Two%20Best%20Non-Overlapping%20Events
from bisect import bisect_right


class Solution:
    def maxTwoEvents(self, events: list[list[int]]) -> int:
        events.sort()
        n = len(events)
        f = [events[-1][2]] * n
        for i in range(n - 2, -1, -1):
            f[i] = max(f[i + 1], events[i][2])
        ans = 0
        for _, e, v in events:
            idx = bisect_right(events, e, key=lambda x: x[0])
            if idx < n:
                v += f[idx]
            ans = max(ans, v)
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.maxTwoEvents([[1, 3, 2], [4, 5, 2], [2, 4, 3]]) == 4
        assert self.maxTwoEvents([[1, 3, 2], [4, 5, 2], [1, 5, 5]]) == 5
        assert self.maxTwoEvents([[1, 5, 3], [1, 5, 1], [6, 6, 5]]) == 8
