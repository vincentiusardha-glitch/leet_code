# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0100-0199/0151.Reverse%20Words%20in%20a%20String


class Solution:
    def reverseWords(self, s: str) -> str:
        words = []
        i, n = 0, len(s)
        while i < n:
            while i < n and s[i] == " ":
                i += 1
            if i < n:
                j = i
                while j < n and s[j] != " ":
                    j += 1
                words.append(s[i:j])
                i = j
        return " ".join(words[::-1])

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.reverseWords('the sky is blue') == 'blue is sky the'
        assert self.reverseWords('  hello world  ') == 'world hello'
        assert self.reverseWords('a good   example') == 'example good a'
