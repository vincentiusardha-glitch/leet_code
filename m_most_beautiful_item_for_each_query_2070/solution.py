# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2070.Most%20Beautiful%20Item%20for%20Each%20Query


class Solution:
    def maximumBeauty(self, items: list[list[int]], queries: list[int]) -> list[int]:
        items.sort()
        n, m = len(items), len(queries)
        ans = [0] * len(queries)
        i = mx = 0
        for q, j in sorted(zip(queries, range(m))):
            while i < n and items[i][0] <= q:
                mx = max(mx, items[i][1])
                i += 1
            ans[j] = mx
        return ans

    def run(self):
        # Time Complexity: O(nlog(n)+mlog(m))
        # Space Complexity: O(log(n)+m)

        assert self.maximumBeauty([[1, 2], [3, 2], [2, 4], [5, 6], [3, 5]], [1, 2, 3, 4, 5, 6]) == [2, 4, 5, 5, 6, 6]
        assert self.maximumBeauty([[1, 2], [1, 2], [1, 3], [1, 4]], [1]) == [4]
        assert self.maximumBeauty([[10, 1000]], [5]) == [0]
