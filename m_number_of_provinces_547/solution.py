# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0500-0599/0547.Number%20of%20Provinces


class Solution:
    def findCircleNum(self, isConnected: list[list[int]]) -> int:
        def dfs(i: int):
            vis[i] = True
            for j, x in enumerate(isConnected[i]):
                if not vis[j] and x:
                    dfs(j)

        n = len(isConnected)
        vis = [False] * n
        ans = 0
        for i in range(n):
            if not vis[i]:
                dfs(i)
                ans += 1
        return ans

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.findCircleNum([[1, 1, 0], [1, 1, 0], [0, 0, 1]]) == 2
        assert self.findCircleNum([[1, 0, 0], [0, 1, 0], [0, 0, 1]]) == 3
