# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1881.Maximum%20Value%20after%20Insertion


class Solution:
    def maxValue(self, n: str, x: int) -> str:
        i = 0
        if n[0] == "-":
            i += 1
            while i < len(n) and int(n[i]) <= x:
                i += 1
        else:
            while i < len(n) and int(n[i]) >= x:
                i += 1
        return n[:i] + str(x) + n[i:]

    def run(self):
        # Time Complexity: O(m)
        # Space Complexity: O(1)

        assert self.maxValue('99', 9) == '999'
        assert self.maxValue('-13', 2) == '-123'
