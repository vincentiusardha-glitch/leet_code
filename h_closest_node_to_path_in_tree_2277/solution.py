class Solution:
    def closestNode(
        self, n: int, edges: list[list[int]], query: list[list[int]]
    ) -> list[int]:
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        parent = [0] * n
        depth = [0] * n
        stack = [0]
        while stack:
            u = stack.pop()
            for v in graph[u]:
                if v != parent[u]:
                    parent[v] = u
                    depth[v] = depth[u] + 1
                    stack.append(v)

        def lca(a: int, b: int) -> int:
            while a != b:
                if depth[a] < depth[b]:
                    b = parent[b]
                else:
                    a = parent[a]
            return a

        # The three paths meet at the deepest pairwise ancestor.
        return [
            max((lca(a, b), lca(a, c), lca(b, c)), key=depth.__getitem__)
            for a, b, c in query
        ]

    def run(self):
        # Time Complexity: O(n*q)
        # Space Complexity: O(n)

        assert self.closestNode(
            7, [[0, 1], [0, 2], [0, 3], [1, 4], [2, 5], [2, 6]], [[5, 3, 4], [5, 3, 6]]
        ) == [0, 2]
        assert self.closestNode(3, [[0, 1], [1, 2]], [[0, 1, 2]]) == [1]
        assert self.closestNode(3, [[0, 1], [1, 2]], [[0, 0, 0]]) == [0]
