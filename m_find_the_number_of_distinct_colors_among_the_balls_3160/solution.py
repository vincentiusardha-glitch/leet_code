# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3160.Find%20the%20Number%20of%20Distinct%20Colors%20Among%20the%20Balls
from collections import Counter


class Solution:
    def queryResults(self, limit: int, queries: list[list[int]]) -> list[int]:
        g = {}
        cnt = Counter()
        ans = []
        for x, y in queries:
            cnt[y] += 1
            if x in g:
                cnt[g[x]] -= 1
                if cnt[g[x]] == 0:
                    cnt.pop(g[x])
            g[x] = y
            ans.append(len(cnt))
        return ans

    def run(self):
        # Time Complexity: O(m)
        # Space Complexity: O(m)

        assert self.queryResults(4, [[1, 4], [2, 5], [1, 3], [3, 4]]) == [1, 2, 2, 3]
        assert self.queryResults(4, [[0, 1], [1, 2], [2, 2], [3, 4], [4, 5]]) == [1, 2, 2, 3, 4]
