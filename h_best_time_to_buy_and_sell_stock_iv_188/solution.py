class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        held = [-prices[0]] * (k + 1)
        sold = [0] * (k + 1)
        for price in prices:
            for i in range(1, k + 1):
                held[i] = max(held[i], sold[i - 1] - price)
                sold[i] = max(sold[i], held[i] + price)
        return sold[k]

    def run(self):
        # Time Complexity: O(n * k)
        # Space Complexity: O(k)

        assert self.maxProfit(2, [3, 2, 6, 5, 0, 3]) == 7
        assert self.maxProfit(1, [3, 2, 6, 5, 0, 3]) == 4
        assert self.maxProfit(3, [3, 1]) == 0
