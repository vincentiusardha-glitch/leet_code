# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4100-4199/4108.Minimum%20Cost%20to%20Make%20Red%20Nodes%20Connected


class Solution:
    def minCost(self, n: int, colors: str, edges: list[list[int]]) -> int:
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        order = [0]
        parent = [-1] * n
        for u in order:
            for v in graph[u]:
                if v != parent[u]:
                    order.append(v)
                    parent[v] = u

        # Start with all nodes blue. Keep only profitable connected branches.
        size = [1] * n
        gain = [0] * n
        baseline = best = 0
        for u in reversed(order):
            if colors[u] == "R":
                baseline += size[u]
                gain[u] += size[u]
            else:
                gain[u] -= size[u]
            best = max(best, gain[u])
            if u:
                size[parent[u]] += size[u]
                gain[parent[u]] += max(0, gain[u])
        return baseline - best

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minCost(3, 'RBR', [[0, 1], [1, 2]]) == 1
        assert self.minCost(3, 'RBR', [[0, 1], [0, 2]]) == 0
        assert self.minCost(4, 'BRRR', [[0, 1], [0, 2], [0, 3]]) == 2
        assert self.minCost(3, 'BBB', [[0, 1], [1, 2]]) == 0
