# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4001.Aggregate%20Two%20Time%20Series


class Solution:
    def aggregateTimeSeries(
        self, series1: list[list[int]], series2: list[list[int]]
    ) -> list[list[int]]:
        m, n = len(series1), len(series2)
        i = j = 0
        ans = []
        while i < m and j < n:
            t1, v1 = series1[i]
            t2, v2 = series2[j]
            if t1 == t2:
                ans.append([t1, v1 + v2])
                i += 1
                j += 1
            elif t1 < t2:
                ans.append([t1, v1 + v2])
                i += 1
            else:
                ans.append([t2, v1 + v2])
                j += 1
        while i < m:
            ans.append(series1[i])
            i += 1
        while j < n:
            ans.append(series2[j])
            j += 1
        return ans

    def run(self):
        # Time Complexity: O(n+m)
        # Space Complexity: O(n+m)

        assert self.aggregateTimeSeries([[1, 3], [4, 1]], [[2, 2], [5, 2]]) == [[1, 5], [2, 3], [4, 3], [5, 2]]
        assert self.aggregateTimeSeries([[1, 5], [3, 1]], [[2, 2]]) == [[1, 7], [2, 3], [3, 1]]
        assert self.aggregateTimeSeries([[1, 5]], [[1000000000, 2]]) == [[1, 7], [1000000000, 2]]
