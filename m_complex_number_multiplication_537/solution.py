# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0500-0599/0537.Complex%20Number%20Multiplication


class Solution:
    def complexNumberMultiply(self, num1: str, num2: str) -> str:
        a1, b1 = map(int, num1[:-1].split("+"))
        a2, b2 = map(int, num2[:-1].split("+"))
        return f"{a1 * a2 - b1 * b2}+{a1 * b2 + a2 * b1}i"

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.complexNumberMultiply('1+1i', '1+1i') == '0+2i'
        assert self.complexNumberMultiply('1+-1i', '1+-1i') == '0+-2i'
