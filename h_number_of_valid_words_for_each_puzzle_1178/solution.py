# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1178.Number%20of%20Valid%20Words%20for%20Each%20Puzzle
from collections import Counter


class Solution:
    def findNumOfValidWords(self, words: list[str], puzzles: list[str]) -> list[int]:
        cnt = Counter()
        for w in words:
            mask = 0
            for c in w:
                mask |= 1 << (ord(c) - ord("a"))
            cnt[mask] += 1

        ans = []
        for p in puzzles:
            mask = 0
            for c in p:
                mask |= 1 << (ord(c) - ord("a"))
            x, i, j = 0, ord(p[0]) - ord("a"), mask
            while j:
                if j >> i & 1:
                    x += cnt[j]
                j = (j - 1) & mask
            ans.append(x)
        return ans

    def run(self):
        # Time Complexity: O(n*w+128*q)
        # Space Complexity: O(n)

        assert self.findNumOfValidWords(
            ["aaaa", "asas", "able", "ability", "actt", "actor", "access"],
            ["aboveyz", "abrodyz", "abslute", "absoryz", "actresz", "gaswxyz"],
        ) == [1, 1, 3, 2, 4, 0]
        assert self.findNumOfValidWords(
            ["apple", "pleas", "please"],
            ["aelwxyz", "aelpxyz", "aelpsxy", "saelpxy", "xaelpsy"],
        ) == [0, 1, 3, 2, 0]
