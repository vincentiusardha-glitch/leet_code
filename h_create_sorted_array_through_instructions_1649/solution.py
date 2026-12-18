# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1649.Create%20Sorted%20Array%20through%20Instructions


class BinaryIndexedTree:
    def __init__(self, n):
        self.n = n
        self.c = [0] * (n + 1)

    def update(self, x: int, v: int):
        while x <= self.n:
            self.c[x] += v
            x += x & -x

    def query(self, x: int) -> int:
        s = 0
        while x:
            s += self.c[x]
            x -= x & -x
        return s


class Solution:
    def createSortedArray(self, instructions: list[int]) -> int:
        m = max(instructions)
        tree = BinaryIndexedTree(m)
        ans = 0
        mod = 10**9 + 7
        for i, x in enumerate(instructions):
            cost = min(tree.query(x - 1), i - tree.query(x))
            ans += cost
            tree.update(x, 1)
        return ans % mod

    def run(self):
        # Time Complexity: O(n log V)
        # Space Complexity: O(V)

        assert self.createSortedArray([1, 5, 6, 2]) == 1
        assert self.createSortedArray([1, 2, 3, 6, 5, 4]) == 3
        assert self.createSortedArray([1, 3, 3, 3, 2, 4, 2, 1, 2]) == 4
