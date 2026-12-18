# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1125.Smallest%20Sufficient%20Team
from math import inf


class Solution:
    def smallestSufficientTeam(
        self, req_skills: list[str], people: list[list[str]]
    ) -> list[int]:
        d = {s: i for i, s in enumerate(req_skills)}
        m, n = len(req_skills), len(people)
        p = [0] * n
        for i, ss in enumerate(people):
            for s in ss:
                p[i] |= 1 << d[s]
        f = [inf] * (1 << m)
        g = [0] * (1 << m)
        h = [0] * (1 << m)
        f[0] = 0
        for i in range(1 << m):
            if f[i] == inf:
                continue
            for j in range(n):
                if f[i] + 1 < f[i | p[j]]:
                    f[i | p[j]] = f[i] + 1
                    g[i | p[j]] = j
                    h[i | p[j]] = i
        i = (1 << m) - 1
        ans = []
        while i:
            ans.append(g[i])
            i = h[i]
        return ans

    def run(self):
        # Time Complexity: O(n*m*2^m)
        # Space Complexity: O(m*2^m)

        assert sorted(
            self.smallestSufficientTeam(
                ["java", "nodejs", "reactjs"],
                [["java"], ["nodejs"], ["nodejs", "reactjs"]],
            )
        ) == sorted([0, 2])
        assert sorted(
            self.smallestSufficientTeam(
                ["algorithms", "math", "java", "reactjs", "csharp", "aws"],
                [
                    ["algorithms", "math", "java"],
                    ["algorithms", "math", "reactjs"],
                    ["java", "csharp", "aws"],
                    ["reactjs", "csharp"],
                    ["csharp", "math"],
                    ["aws", "java"],
                ],
            )
        ) == sorted([1, 2])
