# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2559.Count%20Vowel%20Strings%20in%20Ranges
from bisect import bisect_left, bisect_right


class Solution:
    def vowelStrings(self, words: list[str], queries: list[list[int]]) -> list[int]:
        vowels = set("aeiou")
        nums = [i for i, w in enumerate(words) if w[0] in vowels and w[-1] in vowels]
        return [bisect_right(nums, r) - bisect_left(nums, l) for l, r in queries]

    def run(self):
        # Time Complexity: O(n+mlog(n))
        # Space Complexity: O(n)

        assert self.vowelStrings(['aba', 'bcb', 'ece', 'aa', 'e'], [[0, 2], [1, 4], [1, 1]]) == [2, 3, 0]
        assert self.vowelStrings(['a', 'e', 'i'], [[0, 2], [0, 1], [2, 2]]) == [3, 2, 1]
