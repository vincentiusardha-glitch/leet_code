# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3593.Minimum%20Increments%20to%20Equalize%20Leaf%20Paths


class Solution:
    def minIncrease(self, n: int, edges: list[list[int]], cost: list[int]) -> int:
        g = [[] for _ in range(n)]
        for a, b in edges:
            g[a].append(b)
            g[b].append(a)
        order = [(0, -1)]
        for u, p in order:
            order.extend((v, u) for v in g[u] if v != p)
        sums = cost[:]
        ans = 0
        for u, p in reversed(order):
            paths = [sums[v] for v in g[u] if v != p]
            longest = max(paths, default=0)
            sums[u] += longest
            ans += sum(x < longest for x in paths)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minIncrease(3, [[0, 1], [0, 2]], [2, 1, 3]) == 1
        assert self.minIncrease(3, [[0, 1], [1, 2]], [5, 1, 4]) == 0
        assert self.minIncrease(5, [[0, 4], [0, 1], [1, 2], [1, 3]], [3, 4, 1, 1, 7]) == 1
