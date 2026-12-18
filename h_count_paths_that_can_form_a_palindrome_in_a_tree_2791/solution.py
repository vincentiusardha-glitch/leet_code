# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2791.Count%20Paths%20That%20Can%20Form%20a%20Palindrome%20in%20a%20Tree
from collections import Counter, defaultdict


class Solution:
    def countPalindromePaths(self, parent: list[int], s: str) -> int:
        def dfs(i: int, xor: int):
            nonlocal ans
            for j, v in g[i]:
                x = xor ^ v
                ans += cnt[x]
                for k in range(26):
                    ans += cnt[x ^ (1 << k)]
                cnt[x] += 1
                dfs(j, x)

        n = len(parent)
        g = defaultdict(list)
        for i in range(1, n):
            p = parent[i]
            g[p].append((i, 1 << (ord(s[i]) - ord("a"))))
        ans = 0
        cnt = Counter({0: 1})
        dfs(0, 0)
        return ans

    def run(self):
        # Time Complexity: O(26*n)
        # Space Complexity: O(n)

        assert self.countPalindromePaths([-1, 0, 0, 1, 1, 2], "acaabc") == 8
        assert self.countPalindromePaths([-1, 0, 0, 0, 0], "aaaaa") == 10
