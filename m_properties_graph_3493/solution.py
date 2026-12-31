# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3493.Properties%20Graph


class Solution:
    def numberOfComponents(self, properties: list[list[int]], k: int) -> int:
        def dfs(i: int) -> None:
            vis[i] = True
            for j in g[i]:
                if not vis[j]:
                    dfs(j)

        n = len(properties)
        ss = list(map(set, properties))
        g = [[] for _ in range(n)]
        for i, s1 in enumerate(ss):
            for j in range(i):
                s2 = ss[j]
                if len(s1 & s2) >= k:
                    g[i].append(j)
                    g[j].append(i)
        ans = 0
        vis = [False] * n
        for i in range(n):
            if not vis[i]:
                dfs(i)
                ans += 1
        return ans

    def run(self):
        # Time Complexity: O(n^2m)
        # Space Complexity: O(nm)

        assert self.numberOfComponents([[1, 2], [1, 1], [3, 4], [4, 5], [5, 6], [7, 7]], 1) == 3
        assert self.numberOfComponents([[1, 2, 3], [2, 3, 4], [4, 3, 5]], 2) == 1
        assert self.numberOfComponents([[1, 1], [1, 1]], 2) == 2
