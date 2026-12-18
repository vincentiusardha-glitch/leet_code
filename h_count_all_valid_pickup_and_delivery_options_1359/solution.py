# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1359.Count%20All%20Valid%20Pickup%20and%20Delivery%20Options


class Solution:
    def countOrders(self, n: int) -> int:
        mod = 10**9 + 7
        f = 1
        for i in range(2, n + 1):
            f = (f * i * (2 * i - 1)) % mod
        return f

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.countOrders(1) == 1
        assert self.countOrders(2) == 6
        assert self.countOrders(3) == 90
