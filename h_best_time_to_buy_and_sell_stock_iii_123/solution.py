class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        first = second = -prices[0]
        profit = total = 0
        for price in prices:
            first = max(first, -price)
            profit = max(profit, first + price)
            second = max(second, profit - price)
            total = max(total, second + price)
        return total

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxProfit([1, 4, 2, 6]) == 7
        assert self.maxProfit([4, 3, 2]) == 0
        assert self.maxProfit([3, 3, 5, 0, 0, 3, 1, 4]) == 6
