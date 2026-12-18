# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2307.Check%20for%20Contradictions%20in%20Equations
from collections import defaultdict


class Solution:
    def checkContradictions(
        self, equations: list[list[str]], values: list[float]
    ) -> bool:
        def find(x: int) -> int:
            if p[x] != x:
                root = find(p[x])
                w[x] *= w[p[x]]
                p[x] = root
            return p[x]

        d = defaultdict(int)
        n = 0
        for e in equations:
            for s in e:
                if s not in d:
                    d[s] = n
                    n += 1
        p = list(range(n))
        w = [1.0] * n
        eps = 1e-5
        for (a, b), v in zip(equations, values):
            a, b = d[a], d[b]
            pa, pb = find(a), find(b)
            if pa != pb:
                p[pb] = pa
                w[pb] = v * w[a] / w[b]
            elif abs(v * w[a] - w[b]) >= eps:
                return True
        return False

    def run(self):
        # Time Complexity: O(n^3)
        # Space Complexity: O(n^2)

        assert (
            self.checkContradictions(
                [["a", "b"], ["b", "c"], ["a", "c"]], [3, 0.5, 1.5]
            )
            == False
        )
        assert (
            self.checkContradictions(
                [["le", "et"], ["le", "code"], ["code", "et"]], [2, 5, 0.5]
            )
            == True
        )
