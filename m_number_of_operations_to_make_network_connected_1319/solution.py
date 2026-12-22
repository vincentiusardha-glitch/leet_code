# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1319.Number%20of%20Operations%20to%20Make%20Network%20Connected


class Solution:
    def makeConnected(self, n: int, connections: list[list[int]]) -> int:
        def find(x: int) -> int:
            if p[x] != x:
                p[x] = find(p[x])
            return p[x]

        cnt = 0
        p = list(range(n))
        for a, b in connections:
            pa, pb = find(a), find(b)
            if pa == pb:
                cnt += 1
            else:
                p[pa] = pb
                n -= 1
        return -1 if n - 1 > cnt else n - 1

    def run(self):
        # Time Complexity: O((V+E)*log(V))
        # Space Complexity: O(V)

        assert self.makeConnected(4, [[0, 1], [0, 2], [1, 2]]) == 1
        assert self.makeConnected(6, [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3]]) == 2
        assert self.makeConnected(6, [[0, 1], [0, 2], [0, 3], [1, 2]]) == -1
