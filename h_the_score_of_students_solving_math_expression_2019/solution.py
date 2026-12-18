# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2019.The%20Score%20of%20Students%20Solving%20Math%20Expression
from collections import Counter


class Solution:
    def scoreOfStudents(self, s: str, answers: list[int]) -> int:
        def cal(s: str) -> int:
            res, pre = 0, int(s[0])
            for i in range(1, n, 2):
                if s[i] == "*":
                    pre *= int(s[i + 1])
                else:
                    res += pre
                    pre = int(s[i + 1])
            res += pre
            return res

        n = len(s)
        x = cal(s)
        m = (n + 1) >> 1
        f = [[set() for _ in range(m)] for _ in range(m)]
        for i in range(m):
            f[i][i] = {int(s[i << 1])}
        for i in range(m - 1, -1, -1):
            for j in range(i, m):
                for k in range(i, j):
                    for l in f[i][k]:
                        for r in f[k + 1][j]:
                            if s[k << 1 | 1] == "+" and l + r <= 1000:
                                f[i][j].add(l + r)
                            elif s[k << 1 | 1] == "*" and l * r <= 1000:
                                f[i][j].add(l * r)
        cnt = Counter(answers)
        ans = cnt[x] * 5
        for k, v in cnt.items():
            if k != x and k in f[0][m - 1]:
                ans += v << 1
        return ans

    def run(self):
        # Time Complexity: O(n^3*1000^2)
        # Space Complexity: O(n^2*1000)

        assert self.scoreOfStudents("7+3*1*2", [20, 13, 42]) == 7
        assert self.scoreOfStudents("3+5*2", [13, 0, 10, 13, 13, 16, 16]) == 19
        assert self.scoreOfStudents("6+0*1", [12, 9, 6, 4, 8, 6]) == 10
