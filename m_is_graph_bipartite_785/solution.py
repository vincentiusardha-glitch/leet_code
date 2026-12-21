# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0700-0799/0785.Is%20Graph%20Bipartite


class Solution:
    def isBipartite(self, graph: list[list[int]]) -> bool:
        def dfs(a: int, c: int) -> bool:
            color[a] = c
            for b in graph[a]:
                if color[b] == c or (color[b] == 0 and not dfs(b, -c)):
                    return False
            return True

        n = len(graph)
        color = [0] * n
        for i in range(n):
            if color[i] == 0 and not dfs(i, 1):
                return False
        return True

    def run(self):
        # Time Complexity: O(V+E)
        # Space Complexity: O(V)

        assert self.isBipartite([[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]]) == False
        assert self.isBipartite([[1, 3], [0, 2], [1, 3], [0, 2]]) == True
