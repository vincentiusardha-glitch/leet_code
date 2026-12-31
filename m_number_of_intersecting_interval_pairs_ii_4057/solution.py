# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4057.Number%20of%20Intersecting%20Interval%20Pairs%20II


class Solution:
    def countIntersectingIntervals(self, intervals: list[list[int]]) -> int:
        n = len(intervals)
        starts = sorted(s for s, _ in intervals)
        ends = sorted(e for _, e in intervals)
        ans = n * (n - 1) // 2
        i = 0
        for start in starts:
            while i < n and ends[i] < start:
                i += 1
            ans -= i
        return ans

    def run(self):
        # Time Complexity: O(n·log(n))
        # Space Complexity: O(n)

        assert self.countIntersectingIntervals([[1, 2], [2, 3], [3, 4]]) == 2
        assert self.countIntersectingIntervals([[1, 5], [2, 4], [3, 6]]) == 3
        assert self.countIntersectingIntervals([[1, 2], [3, 4], [5, 6]]) == 0
