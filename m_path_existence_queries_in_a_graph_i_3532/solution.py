# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3532.Path%20Existence%20Queries%20in%20a%20Graph%20I


class Solution:
    def pathExistenceQueries(
        self, n: int, nums: list[int], maxDiff: int, queries: list[list[int]]
    ) -> list[bool]:
        g = [0] * n
        cnt = 0
        for i in range(1, n):
            if nums[i] - nums[i - 1] > maxDiff:
                cnt += 1
            g[i] = cnt
        return [g[u] == g[v] for u, v in queries]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.pathExistenceQueries(2, [1, 3], 1, [[0, 0], [0, 1]]) == [True, False]
        assert self.pathExistenceQueries(4, [2, 5, 6, 8], 2, [[0, 1], [0, 2], [1, 3], [2, 3]]) == [False, False, True, True]
