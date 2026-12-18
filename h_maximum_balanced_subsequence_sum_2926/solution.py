# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2926.Maximum%20Balanced%20Subsequence%20Sum
from math import inf
from bisect import bisect_left


class BinaryIndexedTree:
    def __init__(self, n: int):
        self.n = n
        self.c = [-inf] * (n + 1)

    def update(self, x: int, v: int):
        while x <= self.n:
            self.c[x] = max(self.c[x], v)
            x += x & -x

    def query(self, x: int) -> int:
        mx = -inf
        while x:
            mx = max(mx, self.c[x])
            x -= x & -x
        return mx


class Solution:
    def maxBalancedSubsequenceSum(self, nums: list[int]) -> int:
        arr = [x - i for i, x in enumerate(nums)]
        s = sorted(set(arr))
        tree = BinaryIndexedTree(len(s))
        for i, x in enumerate(nums):
            j = bisect_left(s, x - i) + 1
            v = max(tree.query(j), 0) + x
            tree.update(j, v)
        return tree.query(len(s))

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.maxBalancedSubsequenceSum([3, 3, 5, 6]) == 14
        assert self.maxBalancedSubsequenceSum([5, -1, -3, 8]) == 13
        assert self.maxBalancedSubsequenceSum([-2, -1]) == -1
