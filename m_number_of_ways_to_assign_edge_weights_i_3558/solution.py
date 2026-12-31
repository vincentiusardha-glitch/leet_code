# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3558.Number%20of%20Ways%20to%20Assign%20Edge%20Weights%20I


class Solution:
    def assignEdgeWeights(self, edges: list[list[int]]) -> int:
        def dfs(i: int, fa: int = 0) -> int:
            res = 0
            for j in g[i]:
                if j != fa:
                    res = max(res, dfs(j, i) + 1)
            return res

        n = len(edges) + 1
        g = [[] for _ in range(n + 1)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)
        d = dfs(1)
        return pow(2, d - 1, 10**9 + 7)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.assignEdgeWeights([[1, 2]]) == 1
        assert self.assignEdgeWeights([[1, 2], [1, 3], [3, 4], [3, 5]]) == 2
