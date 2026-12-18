# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2589.Minimum%20Time%20to%20Complete%20All%20Tasks


class Solution:
    def findMinimumTime(self, tasks: list[list[int]]) -> int:
        tasks.sort(key=lambda x: x[1])
        vis = [0] * 2010
        ans = 0
        for start, end, duration in tasks:
            duration -= sum(vis[start : end + 1])
            i = end
            while i >= start and duration > 0:
                if not vis[i]:
                    duration -= 1
                    vis[i] = 1
                    ans += 1
                i -= 1
        return ans

    def run(self):
        # Time Complexity: O(n*V)
        # Space Complexity: O(V)

        assert self.findMinimumTime([[2, 3, 1], [4, 5, 1], [1, 5, 2]]) == 2
        assert self.findMinimumTime([[1, 3, 2], [2, 5, 3], [5, 6, 2]]) == 4
