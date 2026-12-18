# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2736.Maximum%20Sum%20Queries
from bisect import bisect_left


class BinaryIndexedTree:
    __slots__ = ["n", "c"]

    def __init__(self, n: int):
        self.n = n
        self.c = [-1] * (n + 1)

    def update(self, x: int, v: int):
        while x <= self.n:
            self.c[x] = max(self.c[x], v)
            x += x & -x

    def query(self, x: int) -> int:
        mx = -1
        while x:
            mx = max(mx, self.c[x])
            x -= x & -x
        return mx


class Solution:
    def maximumSumQueries(
        self, nums1: list[int], nums2: list[int], queries: list[list[int]]
    ) -> list[int]:
        nums = sorted(zip(nums1, nums2), key=lambda x: -x[0])
        nums2.sort()
        n, m = len(nums1), len(queries)
        ans = [-1] * m
        j = 0
        tree = BinaryIndexedTree(n)
        for i in sorted(range(m), key=lambda i: -queries[i][0]):
            x, y = queries[i]
            while j < n and nums[j][0] >= x:
                k = n - bisect_left(nums2, nums[j][1])
                tree.update(k, nums[j][0] + nums[j][1])
                j += 1
            k = n - bisect_left(nums2, y)
            ans[i] = tree.query(k)
        return ans

    def run(self):
        # Time Complexity: O((n+q)* log (n+q))
        # Space Complexity: O(n+q)

        assert self.maximumSumQueries(
            [4, 3, 1, 2], [2, 4, 9, 5], [[4, 1], [1, 3], [2, 5]]
        ) == [6, 10, 7]
        assert self.maximumSumQueries(
            [3, 2, 5], [2, 3, 4], [[4, 4], [3, 2], [1, 1]]
        ) == [9, 9, 9]
        assert self.maximumSumQueries([2, 1], [2, 3], [[3, 3]]) == [-1]
