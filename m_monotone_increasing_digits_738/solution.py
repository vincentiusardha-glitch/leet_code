# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0700-0799/0738.Monotone%20Increasing%20Digits


class Solution:
    def monotoneIncreasingDigits(self, n: int) -> int:
        s = list(str(n))
        i = 1
        while i < len(s) and s[i - 1] <= s[i]:
            i += 1
        if i < len(s):
            while i and s[i - 1] > s[i]:
                s[i - 1] = str(int(s[i - 1]) - 1)
                i -= 1
            i += 1
            while i < len(s):
                s[i] = '9'
                i += 1
        return int(''.join(s))

    def run(self):
        # Time Complexity: O(d)
        # Space Complexity: O(d)

        assert self.monotoneIncreasingDigits(10) == 9
        assert self.monotoneIncreasingDigits(1234) == 1234
        assert self.monotoneIncreasingDigits(332) == 299
