class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x: int) -> int:
        while x != self.parent[x]:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, x: int, y: int) -> bool:
        a, b = self.find(x), self.find(y)
        if a == b:
            return False
        if self.size[a] < self.size[b]:
            a, b = b, a
        self.parent[b] = a
        self.size[a] += self.size[b]
        return True


class Solution:
    def findRedundantDirectedConnection(self, edges: list[list[int]]) -> list[int]:
        parent = {}
        first = second = None
        for edge in edges:
            a, b = edge
            if b in parent:
                first, second = parent[b], edge
                break
            parent[b] = edge
        groups = UnionFind(len(edges) + 1)
        for edge in edges:
            if edge == second:
                continue
            if not groups.union(*edge):
                return first or edge
        return second

    def run(self):
        # Time Complexity: O(n alpha(n))
        # Space Complexity: O(n)

        assert self.findRedundantDirectedConnection([[1, 2], [1, 3], [2, 3]]) == [2, 3]
        assert self.findRedundantDirectedConnection([[1, 2], [2, 3], [3, 1]]) == [3, 1]
        assert self.findRedundantDirectedConnection(
            [[2, 1], [3, 1], [4, 2], [1, 4]]
        ) == [2, 1]
