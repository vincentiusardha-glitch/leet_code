# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3975.Filter%20Occupied%20Intervals


class Solution:
    def filterOccupiedIntervals(
        self, occupiedIntervals: list[list[int]], freeStart: int, freeEnd: int
    ) -> list[list[int]]:
        occupiedIntervals.sort(key=lambda x: x[0])
        busy = [occupiedIntervals[0]]
        for interval in occupiedIntervals[1:]:
            if busy[-1][1] + 1 < interval[0]:
                busy.append(interval)
            else:
                busy[-1][1] = max(busy[-1][1], interval[1])
        ans = []
        for interval in busy:
            if interval[1] < freeStart or freeEnd < interval[0]:
                ans.append(interval)
            else:
                if interval[0] < freeStart:
                    ans.append([interval[0], freeStart - 1])
                if interval[1] > freeEnd:
                    ans.append([freeEnd + 1, interval[1]])
        return ans

    def run(self):
        # Time Complexity: O((m+n)·log(m+n))
        # Space Complexity: O(m+n)

        assert self.filterOccupiedIntervals([[2, 6], [4, 8], [10, 10], [10, 12], [14, 16]], 7, 11) == [[2, 6], [12, 12], [14, 16]]
        assert self.filterOccupiedIntervals([[1, 5], [2, 3]], 3, 8) == [[1, 2]]
