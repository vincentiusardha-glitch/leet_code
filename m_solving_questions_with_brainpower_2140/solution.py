# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2140.Solving%20Questions%20With%20Brainpower
from functools import cache


class Solution:
    def mostPoints(self, questions: list[list[int]]) -> int:
        @cache
        def dfs(i: int) -> int:
            if i >= len(questions):
                return 0
            p, b = questions[i]
            return max(p + dfs(i + b + 1), dfs(i + 1))

        return dfs(0)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.mostPoints([[3, 2], [4, 3], [4, 4], [2, 5]]) == 5
        assert self.mostPoints([[1, 1], [2, 2], [3, 3], [4, 4], [5, 5]]) == 7
