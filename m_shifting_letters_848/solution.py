# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0848.Shifting%20Letters
from string import ascii_lowercase


class Solution:
    def shiftingLetters(self, s: str, shifts: list[int]) -> str:
        n, t = len(s), 0
        s = list(s)
        for i in range(n - 1, -1, -1):
            t += shifts[i]
            j = (ord(s[i]) - ord("a") + t) % 26
            s[i] = ascii_lowercase[j]
        return "".join(s)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.shiftingLetters('abc', [3, 5, 9]) == 'rpl'
        assert self.shiftingLetters('aaa', [1, 2, 3]) == 'gfd'
