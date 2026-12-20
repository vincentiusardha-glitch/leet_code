# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0600-0699/0684.Redundant%20Connection


class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        def find(x: int) -> int:
            if p[x] != x:
                p[x] = find(p[x])
            return p[x]

        p = list(range(len(edges)))
        for a, b in edges:
            pa, pb = find(a - 1), find(b - 1)
            if pa == pb:
                return [a, b]
            p[pa] = pb

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.findRedundantConnection([[1, 2], [1, 3], [2, 3]]) == [2, 3]
        assert self.findRedundantConnection([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]) == [1, 4]
