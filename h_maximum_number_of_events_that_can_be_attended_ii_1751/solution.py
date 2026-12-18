# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1751.Maximum%20Number%20of%20Events%20That%20Can%20Be%20Attended%20II
from functools import cache
from bisect import bisect_right


class Solution:
    def maxValue(self, events: list[list[int]], k: int) -> int:
        @cache
        def dfs(i: int, k: int) -> int:
            if i >= len(events):
                return 0
            _, ed, val = events[i]
            ans = dfs(i + 1, k)
            if k:
                j = bisect_right(events, ed, lo=i + 1, key=lambda x: x[0])
                ans = max(ans, dfs(j, k - 1) + val)
            return ans

        events.sort()
        return dfs(0, k)

    def run(self):
        # Time Complexity: O(n*k+n log n)
        # Space Complexity: O(n*k)

        assert self.maxValue([[1, 2, 4], [3, 4, 3], [2, 3, 1]], 2) == 7
        assert self.maxValue([[1, 2, 4], [3, 4, 3], [2, 3, 10]], 2) == 10
        assert self.maxValue([[1, 1, 1], [2, 2, 2], [3, 3, 3], [4, 4, 4]], 3) == 9
