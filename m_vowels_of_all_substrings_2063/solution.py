# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2063.Vowels%20of%20All%20Substrings


class Solution:
    def countVowels(self, word: str) -> int:
        n = len(word)
        return sum((i + 1) * (n - i) for i, c in enumerate(word) if c in 'aeiou')

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.countVowels('aba') == 6
        assert self.countVowels('abc') == 3
        assert self.countVowels('ltcd') == 0
