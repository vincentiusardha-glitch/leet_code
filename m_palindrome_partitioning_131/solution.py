# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0100-0199/0131.Palindrome%20Partitioning


class Solution:
    def partition(self, s: str) -> list[list[str]]:
        def dfs(i: int):
            if i == n:
                ans.append(t[:])
                return
            for j in range(i, n):
                if f[i][j]:
                    t.append(s[i : j + 1])
                    dfs(j + 1)
                    t.pop()

        n = len(s)
        f = [[True] * n for _ in range(n)]
        for i in range(n - 1, -1, -1):
            for j in range(i + 1, n):
                f[i][j] = s[i] == s[j] and f[i + 1][j - 1]
        ans = []
        t = []
        dfs(0)
        return ans

    def run(self):
        # Time Complexity: O(n*2^n)
        # Space Complexity: O(n*2^n)

        assert sorted(self.partition('aab')) == sorted([['a', 'a', 'b'], ['aa', 'b']])
        assert sorted(self.partition('a')) == sorted([['a']])
