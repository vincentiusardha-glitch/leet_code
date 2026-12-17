# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1782.Count%20Pairs%20Of%20Nodes
from collections import defaultdict
from bisect import bisect_right


class Solution:
    def countPairs(
        self, n: int, edges: list[list[int]], queries: list[int]
    ) -> list[int]:
        cnt = [0] * n
        g = defaultdict(int)
        for a, b in edges:
            a, b = a - 1, b - 1
            a, b = min(a, b), max(a, b)
            cnt[a] += 1
            cnt[b] += 1
            g[(a, b)] += 1

        s = sorted(cnt)
        ans = [0] * len(queries)
        for i, t in enumerate(queries):
            for j, x in enumerate(s):
                k = bisect_right(s, t - x, lo=j + 1)
                ans[i] += n - k
            for (a, b), v in g.items():
                if cnt[a] + cnt[b] > t and cnt[a] + cnt[b] - v <= t:
                    ans[i] -= 1
        return ans

    def run(self):
        # Time Complexity: O(q*(n+e)+n log n)
        # Space Complexity: O(n+e)

        assert self.countPairs(4, [[1, 2], [2, 4], [1, 3], [2, 3], [2, 1]], [2, 3]) == [
            6,
            5,
        ]
        assert self.countPairs(
            5,
            [[1, 5], [1, 5], [3, 4], [2, 5], [1, 3], [5, 1], [2, 3], [2, 5]],
            [1, 2, 3, 4, 5],
        ) == [10, 10, 9, 8, 6]
