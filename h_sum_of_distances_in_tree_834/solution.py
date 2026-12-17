class Solution:
    def sumOfDistancesInTree(self, n: int, edges: list[list[int]]) -> list[int]:
        graph = [[] for _ in range(n)]
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        parent = [-1] * n
        order = [0]
        for node in order:
            for child in graph[node]:
                if child != parent[node]:
                    parent[child] = node
                    order.append(child)
        sizes = [1] * n
        result = [0] * n
        for node in reversed(order[1:]):
            sizes[parent[node]] += sizes[node]
            result[0] += sizes[node]
        for node in order[1:]:
            # Moving the root closer to the subtree moves it away from all others.
            result[node] = result[parent[node]] + n - 2 * sizes[node]
        return result

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.sumOfDistancesInTree(3, [[0, 1], [1, 2]]) == [3, 2, 3]
        assert self.sumOfDistancesInTree(1, []) == [0]
        assert self.sumOfDistancesInTree(
            6, [[0, 1], [0, 2], [2, 3], [2, 4], [2, 5]]
        ) == [8, 12, 6, 10, 10, 10]
