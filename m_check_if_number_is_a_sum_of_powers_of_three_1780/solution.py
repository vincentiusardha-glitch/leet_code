# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1780.Check%20if%20Number%20is%20a%20Sum%20of%20Powers%20of%20Three


class Solution:
    def checkPowersOfThree(self, n: int) -> bool:
        while n:
            if n % 3 > 1:
                return False
            n //= 3
        return True

    def run(self):
        # Time Complexity: O(log_3n)
        # Space Complexity: O(1)

        assert self.checkPowersOfThree(12) == True
        assert self.checkPowersOfThree(91) == True
        assert self.checkPowersOfThree(21) == False
