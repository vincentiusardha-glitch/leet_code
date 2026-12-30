# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3723.Maximize%20Sum%20of%20Squares%20of%20Digits


class Solution:
    def maxSumOfSquares(self, num: int, sum: int) -> str:
        if num * 9 < sum:
            return ""
        k, s = divmod(sum, 9)
        ans = "9" * k
        if s:
            ans += str(s)
        ans += "0" * (num - len(ans))
        return ans

    def run(self):
        # Time Complexity: O(num)
        # Space Complexity: O(num)

        assert self.maxSumOfSquares(2, 3) == '30'
        assert self.maxSumOfSquares(2, 17) == '98'
        assert self.maxSumOfSquares(1, 10) == ''
