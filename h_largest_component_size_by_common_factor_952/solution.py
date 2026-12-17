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
    def largestComponentSize(self, nums: list[int]) -> int:
        groups = UnionFind(len(nums))
        owner = {}
        for i, x in enumerate(nums):
            p = 2
            while p * p <= x:
                if x % p == 0:
                    groups.union(i, owner.setdefault(p, i))
                    while x % p == 0:
                        x //= p
                p += 1
            if x > 1:
                groups.union(i, owner.setdefault(x, i))
        return max(groups.size)

    def run(self):
        # Time Complexity: O(n * sqrt(M) * alpha(n) for maximum M)
        # Space Complexity: O(n + M)

        assert self.largestComponentSize([4, 6, 15, 35]) == 4
        assert self.largestComponentSize([1, 2, 3]) == 1
        assert self.largestComponentSize([20, 50, 9, 63]) == 2
