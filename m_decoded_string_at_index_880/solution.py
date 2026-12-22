# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0880.Decoded%20String%20at%20Index


class Solution:
    def decodeAtIndex(self, s: str, k: int) -> str:
        m = 0
        for c in s:
            if c.isdigit():
                m *= int(c)
            else:
                m += 1
        for c in s[::-1]:
            k %= m
            if k == 0 and c.isalpha():
                return c
            if c.isdigit():
                m //= int(c)
            else:
                m -= 1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.decodeAtIndex('leet2code3', 10) == 'o'
        assert self.decodeAtIndex('ha22', 5) == 'h'
        assert self.decodeAtIndex('a2345678999999999999999', 1) == 'a'
