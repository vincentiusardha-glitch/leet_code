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
    def numSimilarGroups(self, strs: list[str]) -> int:
        groups = UnionFind(len(strs))
        total = len(strs)
        for i, a in enumerate(strs):
            for j in range(i):
                diff = 0
                for x, y in zip(a, strs[j]):
                    diff += x != y
                    if diff > 2:
                        break
                if diff <= 2 and groups.union(i, j):
                    total -= 1
        return total

    def run(self):
        # Time Complexity: O(n^2 * (L + alpha(n)))
        # Space Complexity: O(n)

        assert self.numSimilarGroups(["tars", "rats", "arts", "star"]) == 2
        assert self.numSimilarGroups(["abc", "abc"]) == 1
        assert self.numSimilarGroups(["abc", "bca"]) == 2
