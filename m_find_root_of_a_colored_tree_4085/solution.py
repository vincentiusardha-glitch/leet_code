# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4085.Find%20Root%20of%20a%20Colored%20Tree


class Solution:
    def findColoredRoot(self, edges: list[list[int]], colors: str) -> int:
        d = {"W": 0, "R": 1, "B": 2}
        n = len(colors)
        g = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)
        ans = -1
        for u, vs in enumerate(g):
            if len(vs) > 3:
                return -1
            cnt = [0] * 3
            for v in vs:
                cnt[d[colors[v]]] += 1
            c = d[colors[u]]
            if cnt[c] > 0 or cnt[(c + 2) % 3] > 1:
                return -1
            if len(vs) < 3 and cnt[(c + 2) % 3] == 0:
                ans = u
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.findColoredRoot([[3, 1], [3, 2], [1, 4], [2, 0]], 'BRRWB') == 3
        assert self.findColoredRoot([[0, 1], [1, 2], [2, 3]], 'RBRB') == -1
