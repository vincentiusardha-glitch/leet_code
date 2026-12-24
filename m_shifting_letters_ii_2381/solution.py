# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2381.Shifting%20Letters%20II


class Solution:
    def shiftingLetters(self, s: str, shifts: list[list[int]]) -> str:
        n = len(s)
        d = [0] * (n + 1)
        for i, j, v in shifts:
            if v == 0:
                v = -1
            d[i] += v
            d[j + 1] -= v
        for i in range(1, n + 1):
            d[i] += d[i - 1]
        return ''.join(
            chr(ord('a') + (ord(s[i]) - ord('a') + d[i] + 26) % 26) for i in range(n)
        )

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.shiftingLetters('abc', [[0, 1, 0], [1, 2, 1], [0, 2, 1]]) == 'ace'
        assert self.shiftingLetters('dztz', [[0, 0, 0], [1, 1, 1]]) == 'catz'
