# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1414.Find%20the%20Minimum%20Number%20of%20Fibonacci%20Numbers%20Whose%20Sum%20Is%20K


class Solution:
    def findMinFibonacciNumbers(self, k: int) -> int:
        a = b = 1
        while b <= k:
            a, b = b, a + b
        ans = 0
        while k:
            if k >= b:
                k -= b
                ans += 1
            a, b = b - a, a
        return ans

    def run(self):
        # Time Complexity: O(log(k))
        # Space Complexity: O(1)

        assert self.findMinFibonacciNumbers(7) == 2
        assert self.findMinFibonacciNumbers(10) == 2
        assert self.findMinFibonacciNumbers(19) == 3
