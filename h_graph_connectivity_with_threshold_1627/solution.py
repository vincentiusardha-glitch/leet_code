# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1627.Graph%20Connectivity%20With%20Threshold


class UnionFind:
    def __init__(self, n):
        self.p = list(range(n))
        self.size = [1] * n

    def find(self, x):
        if self.p[x] != x:
            self.p[x] = self.find(self.p[x])
        return self.p[x]

    def union(self, a, b):
        pa, pb = self.find(a), self.find(b)
        if pa == pb:
            return False
        if self.size[pa] > self.size[pb]:
            self.p[pb] = pa
            self.size[pa] += self.size[pb]
        else:
            self.p[pa] = pb
            self.size[pb] += self.size[pa]
        return True


class Solution:
    def areConnected(
        self, n: int, threshold: int, queries: list[list[int]]
    ) -> list[bool]:
        uf = UnionFind(n + 1)
        for a in range(threshold + 1, n + 1):
            for b in range(a + a, n + 1, a):
                uf.union(a, b)
        return [uf.find(a) == uf.find(b) for a, b in queries]

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.areConnected(6, 2, [[1, 4], [2, 5], [3, 6]]) == [False, False, True]
        assert self.areConnected(6, 0, [[4, 5], [3, 4], [3, 2], [2, 6], [1, 3]]) == [
            True,
            True,
            True,
            True,
            True,
        ]
        assert self.areConnected(5, 1, [[4, 5], [4, 5], [3, 2], [2, 3], [3, 4]]) == [
            False,
            False,
            False,
            False,
            False,
        ]
