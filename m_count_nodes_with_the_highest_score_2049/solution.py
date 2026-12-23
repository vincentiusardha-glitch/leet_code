# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2049.Count%20Nodes%20With%20the%20Highest%20Score


class Solution:
    def countHighestScoreNodes(self, parents: list[int]) -> int:
        def dfs(i: int, fa: int):
            cnt = score = 1
            for j in g[i]:
                if j != fa:
                    t = dfs(j, i)
                    score *= t
                    cnt += t
            if n - cnt:
                score *= n - cnt
            nonlocal ans, mx
            if mx < score:
                mx = score
                ans = 1
            elif mx == score:
                ans += 1
            return cnt

        n = len(parents)
        g = [[] for _ in range(n)]
        for i in range(1, n):
            g[parents[i]].append(i)
        ans = mx = 0
        dfs(0, -1)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.countHighestScoreNodes([-1, 2, 0, 2, 0]) == 3
        assert self.countHighestScoreNodes([-1, 2, 0]) == 2
