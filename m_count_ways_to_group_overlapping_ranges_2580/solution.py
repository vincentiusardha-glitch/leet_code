# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2580.Count%20Ways%20to%20Group%20Overlapping%20Ranges


class Solution:
    def countWays(self, ranges: list[list[int]]) -> int:
        ranges.sort()
        cnt, mx = 0, -1
        for start, end in ranges:
            if start > mx:
                cnt += 1
            mx = max(mx, end)
        mod = 10**9 + 7
        return pow(2, cnt, mod)

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(log(n))

        assert self.countWays([[6, 10], [5, 15]]) == 2
        assert self.countWays([[1, 3], [10, 20], [2, 5], [4, 8]]) == 4
