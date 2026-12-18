# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1036.Escape%20a%20Large%20Maze
from itertools import pairwise


class Solution:
    def isEscapePossible(
        self, blocked: list[list[int]], source: list[int], target: list[int]
    ) -> bool:
        def dfs(source: list[int], target: list[int], vis: set) -> bool:
            vis.add(tuple(source))
            if len(vis) > m:
                return True
            for a, b in pairwise(dirs):
                x, y = source[0] + a, source[1] + b
                if 0 <= x < n and 0 <= y < n and (x, y) not in s and (x, y) not in vis:
                    if [x, y] == target or dfs([x, y], target, vis):
                        return True
            return False

        s = {(x, y) for x, y in blocked}
        dirs = (-1, 0, 1, 0, -1)
        n = 10**6
        m = len(blocked) ** 2 // 2
        return dfs(source, target, set()) and dfs(target, source, set())

    def run(self):
        # Time Complexity: O(b^2)
        # Space Complexity: O(b^2)

        assert self.isEscapePossible([[0, 1], [1, 0]], [0, 0], [0, 2]) is False
        assert self.isEscapePossible([], [0, 0], [999999, 999999]) is True
