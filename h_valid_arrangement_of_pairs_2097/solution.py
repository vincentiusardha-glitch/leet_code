# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2097.Valid%20Arrangement%20of%20Pairs
from collections import defaultdict


class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        g = defaultdict(list)
        indeg = defaultdict(int)
        for u, v in pairs:
            g[u].append(v)
            indeg[v] += 1

        start = pairs[0][0]
        for u, vs in g.items():
            if len(vs) == indeg[u] + 1:
                start = u
                break

        ans = []

        def dfs(u: int):
            while len(g[u]):
                v = g[u].pop()
                dfs(v)
                ans.append((u, v))

        dfs(start)
        ans.reverse()
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        for pairs in [
            [[5, 1], [4, 5], [11, 9], [9, 4]],
            [[1, 2], [1, 3], [2, 1]],
            [[1, 2], [2, 1]],
        ]:
            expected = sorted(pairs)
            path = self.validArrangement(pairs)
            assert sorted(map(list, path)) == expected
            assert all(a[1] == b[0] for a, b in zip(path, path[1:]))
