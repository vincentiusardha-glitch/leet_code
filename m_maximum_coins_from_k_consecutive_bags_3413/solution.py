# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3413.Maximum%20Coins%20From%20K%20Consecutive%20Bags


class Solution:
    def maximumCoins(self, coins: list[list[int]], k: int) -> int:
        ans = 0
        for intervals in (sorted(coins), sorted((-r, -l, c) for l, r, c in coins)):
            start = total = 0
            for l, r, c in intervals:
                total += (r - l + 1) * c
                while intervals[start][1] <= r - k:
                    a, b, v = intervals[start]
                    total -= (b - a + 1) * v
                    start += 1
                a, _, v = intervals[start]
                ans = max(ans, total - max(0, r - k + 1 - a) * v)
        return ans

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.maximumCoins([[8, 10, 1], [1, 3, 2], [5, 6, 4]], 4) == 10
        assert self.maximumCoins([[1, 10, 3]], 2) == 6
