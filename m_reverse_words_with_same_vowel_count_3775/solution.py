# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3775.Reverse%20Words%20With%20Same%20Vowel%20Count


class Solution:
    def reverseWords(self, s: str) -> str:
        def calc(w: str) -> int:
            return sum(c in "aeiou" for c in w)

        words = s.split()
        cnt = calc(words[0])
        ans = [words[0]]
        for w in words[1:]:
            if calc(w) == cnt:
                ans.append(w[::-1])
            else:
                ans.append(w)
        return " ".join(ans)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.reverseWords('cat and mice') == 'cat dna mice'
        assert self.reverseWords('book is nice') == 'book is ecin'
        assert self.reverseWords('banana healthy') == 'banana healthy'
