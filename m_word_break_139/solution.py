# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0100-0199/0139.Word%20Break


class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        words = set(wordDict)
        n = len(s)
        f = [True] + [False] * n
        for i in range(1, n + 1):
            f[i] = any(f[j] and s[j:i] in words for j in range(i))
        return f[n]

    def run(self):
        # Time Complexity: O(n^3+dictionary_size)
        # Space Complexity: O(n+dictionary_size)

        assert self.wordBreak('leetcode', ['leet', 'code']) == True
        assert self.wordBreak('applepenapple', ['apple', 'pen']) == True
        assert self.wordBreak('catsandog', ['cats', 'dog', 'sand', 'and', 'cat']) == False
