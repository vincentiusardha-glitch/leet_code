# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0400-0499/0473.Matchsticks%20to%20Square


class Solution:
    def makesquare(self, matchsticks: list[int]) -> bool:
        def dfs(u):
            if u == len(matchsticks):
                return True
            for i in range(4):
                if i > 0 and edges[i - 1] == edges[i]:
                    continue
                edges[i] += matchsticks[u]
                if edges[i] <= x and dfs(u + 1):
                    return True
                edges[i] -= matchsticks[u]
            return False

        x, mod = divmod(sum(matchsticks), 4)
        if mod or x < max(matchsticks):
            return False
        edges = [0] * 4
        matchsticks.sort(reverse=True)
        return dfs(0)

    def run(self):
        # Time Complexity: O(n*4^n)
        # Space Complexity: O(n*2^n)

        assert self.makesquare([1, 1, 2, 2, 2]) == True
        assert self.makesquare([3, 3, 3, 3, 4]) == False
