# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1774.Closest%20Dessert%20Cost
from math import inf
from bisect import bisect_left


class Solution:
    def closestCost(
        self, baseCosts: list[int], toppingCosts: list[int], target: int
    ) -> int:
        def dfs(i, t):
            if i >= len(toppingCosts):
                arr.append(t)
                return
            dfs(i + 1, t)
            dfs(i + 1, t + toppingCosts[i])

        arr = []
        dfs(0, 0)
        arr.sort()
        d = ans = inf

        for x in baseCosts:
            for y in arr:
                i = bisect_left(arr, target - x - y)
                for j in (i, i - 1):
                    if 0 <= j < len(arr):
                        t = abs(x + y + arr[j] - target)
                        if d > t or (d == t and ans > x + y + arr[j]):
                            d = t
                            ans = x + y + arr[j]
        return ans

    def run(self):
        # Time Complexity: O(n*3^m)
        # Space Complexity: O(n+m)

        assert self.closestCost([1, 7], [3, 4], 10) == 10
        assert self.closestCost([2, 3], [4, 5, 100], 18) == 17
        assert self.closestCost([3, 10], [2, 5], 9) == 8
