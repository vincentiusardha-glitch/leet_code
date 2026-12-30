# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3613.Minimize%20Maximum%20Component%20Cost


class Solution:
    def minCost(self, n: int, edges: list[list[int]], k: int) -> int:
        def find(x: int) -> int:
            if p[x] != x:
                p[x] = find(p[x])
            return p[x]

        if k == n:
            return 0
        edges.sort(key=lambda x: x[2])
        cnt = n
        p = list(range(n))
        for u, v, w in edges:
            pu, pv = find(u), find(v)
            if pu != pv:
                p[pu] = pv
                cnt -= 1
                if cnt <= k:
                    return w
        return 0

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.minCost(5, [[0, 1, 4], [1, 2, 3], [1, 3, 2], [3, 4, 6]], 2) == 4
        assert self.minCost(4, [[0, 1, 5], [1, 2, 5], [2, 3, 5]], 1) == 5
