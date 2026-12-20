# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0008.String%20to%20Integer%20%28atoi%29


class Solution:
    def myAtoi(self, s: str) -> int:
        if not s:
            return 0
        n = len(s)
        if n == 0:
            return 0
        i = 0
        while s[i] == ' ':
            i += 1
            if i == n:
                return 0
        sign = -1 if s[i] == '-' else 1
        if s[i] in ['-', '+']:
            i += 1
        res, flag = 0, (2**31 - 1) // 10
        while i < n:
            if not s[i].isdigit():
                break
            c = int(s[i])
            if res > flag or (res == flag and c > 7):
                return 2**31 - 1 if sign > 0 else -(2**31)
            res = res * 10 + c
            i += 1
        return sign * res

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.myAtoi('42') == 42
        assert self.myAtoi(' -042') == -42
        assert self.myAtoi('1337c0d3') == 1337
        assert self.myAtoi('0-1') == 0
        assert self.myAtoi('words and 987') == 0
