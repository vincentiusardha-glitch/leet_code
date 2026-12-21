# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1048.Longest%20String%20Chain


class Solution:
    def longestStrChain(self, words: list[str]) -> int:
        def check(a: str, b: str) -> bool:
            if len(a) + 1 != len(b):
                return False
            i = 0
            for c in b:
                if i < len(a) and a[i] == c:
                    i += 1
            return i == len(a)

        words.sort(key=len)
        n = len(words)
        f = [1] * n
        for i in range(n):
            for j in range(i):
                if check(words[j], words[i]):
                    f[i] = max(f[i], f[j] + 1)
        return max(f)

    def run(self):
        # Time Complexity: O(n^2*L)
        # Space Complexity: O(n)

        assert self.longestStrChain(['a', 'b', 'ba', 'bca', 'bda', 'bdca']) == 4
        assert self.longestStrChain(['xbc', 'pcxbcf', 'xb', 'cxbc', 'pcxbc']) == 5
        assert self.longestStrChain(['abcd', 'dbqca']) == 1
