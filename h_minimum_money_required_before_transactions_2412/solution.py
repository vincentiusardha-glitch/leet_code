# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2412.Minimum%20Money%20Required%20Before%20Transactions


class Solution:
    def minimumMoney(self, transactions: list[list[int]]) -> int:
        s = sum(max(0, a - b) for a, b in transactions)
        ans = 0
        for a, b in transactions:
            if a > b:
                ans = max(ans, s + b)
            else:
                ans = max(ans, s + a)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minimumMoney([[2, 1], [5, 0], [4, 2]]) == 10
        assert self.minimumMoney([[3, 0], [0, 3]]) == 3
