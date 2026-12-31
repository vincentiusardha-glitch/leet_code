# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3429.Paint%20House%20IV


class Solution:
    def minCost(self, n: int, cost: list[list[int]]) -> int:
        dp = {(-1, -1): 0}
        for i in range(n // 2):
            dp = {
                (a, b): cost[i][a] + cost[-i - 1][b] + min(
                    v for (x, y), v in dp.items() if x != a and y != b
                )
                for a in range(3) for b in range(3) if a != b
            }
        return min(dp.values())

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minCost(4, [[3, 5, 7], [6, 2, 9], [4, 8, 1], [7, 3, 5]]) == 9
        assert self.minCost(6, [[2, 4, 6], [5, 3, 8], [7, 1, 9], [4, 6, 2], [3, 5, 7], [8, 2, 4]]) == 18
