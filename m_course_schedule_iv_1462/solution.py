# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1462.Course%20Schedule%20IV


class Solution:
    def checkIfPrerequisite(
        self, n: int, prerequisites: list[list[int]], queries: list[list[int]]
    ) -> list[bool]:
        f = [[False] * n for _ in range(n)]
        for a, b in prerequisites:
            f[a][b] = True
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    if f[i][k] and f[k][j]:
                        f[i][j] = True
        return [f[a][b] for a, b in queries]

    def run(self):
        # Time Complexity: O(n^3)
        # Space Complexity: O(n^2)

        assert self.checkIfPrerequisite(2, [[1, 0]], [[0, 1], [1, 0]]) == [False, True]
        assert self.checkIfPrerequisite(2, [], [[1, 0], [0, 1]]) == [False, False]
        assert self.checkIfPrerequisite(3, [[1, 2], [1, 0], [2, 0]], [[1, 0], [1, 2]]) == [True, True]
