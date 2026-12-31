# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4014.Minimum%20Total%20Price%20After%20Applying%20Discounts


class Solution:
    def minPrice(self, prices: list[int], discounts: list[int]) -> float:
        prices.sort()
        discounts.sort()
        i, j = len(prices) - 1, len(discounts) - 1
        ans = 0
        while i >= 0 and j >= 0:
            ans += prices[i] * (100 - discounts[j]) / 100
            i -= 1
            j -= 1
        while i >= 0:
            ans += prices[i]
            i -= 1
        return ans

    def run(self):
        # Time Complexity: O(n·log(n)+m·log(m))
        # Space Complexity: O(n+m)

        assert abs(self.minPrice([10, 30, 21], [50, 60]) - 32.5) < 1e-5
        assert abs(self.minPrice([100, 70], [10, 40, 50]) - 92.0) < 1e-5
        assert abs(self.minPrice([7, 3, 9], [100, 100]) - 3.0) < 1e-5
