# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1483.Kth%20Ancestor%20of%20a%20Tree%20Node


class TreeAncestor:
    def __init__(self, n: int, parent: list[int]):
        self.p = [[-1] * 18 for _ in range(n)]
        for i, fa in enumerate(parent):
            self.p[i][0] = fa
        for j in range(1, 18):
            for i in range(n):
                if self.p[i][j - 1] == -1:
                    continue
                self.p[i][j] = self.p[self.p[i][j - 1]][j - 1]

    def getKthAncestor(self, node: int, k: int) -> int:
        for i in range(17, -1, -1):
            if k >> i & 1:
                node = self.p[node][i]
                if node == -1:
                    break
        return node


class Solution:

    def run(self):
        # Time Complexity: O(n log n+q log n)
        # Space Complexity: O(n log n)

        obj = TreeAncestor(7, [-1, 0, 0, 1, 1, 2, 2])
        assert obj.getKthAncestor(3, 1) == 1
        assert obj.getKthAncestor(5, 2) == 0
        assert obj.getKthAncestor(6, 3) == -1
        assert TreeAncestor(2, [-1, 0]).getKthAncestor(1, 1) == 0
