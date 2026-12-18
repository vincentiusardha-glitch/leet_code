# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2742.Painting%20the%20Walls


class Solution:
    def paintWalls(self, cost: list[int], time: list[int]) -> int:
        n = len(cost)
        # One paid job covers its own wall and up to duration free walls.
        best = [0] + [sum(cost)] * n
        for price, duration in zip(cost, time):
            # Descending order prevents reusing the same paid job.
            for walls in range(n, 0, -1):
                remaining = max(0, walls - duration - 1)
                best[walls] = min(best[walls], price + best[remaining])
        return best[n]

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.paintWalls([1, 2, 3, 2], [1, 2, 3, 2]) == 3
        assert self.paintWalls([2, 3, 4, 2], [1, 1, 1, 1]) == 4
        assert self.paintWalls([1] * 500, [1] * 500) == 250
