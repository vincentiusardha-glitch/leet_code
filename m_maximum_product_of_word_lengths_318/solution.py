# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0300-0399/0318.Maximum%20Product%20of%20Word%20Lengths


class Solution:
    def maxProduct(self, words: list[str]) -> int:
        mask = [0] * len(words)
        ans = 0
        for i, s in enumerate(words):
            for c in s:
                mask[i] |= 1 << (ord(c) - ord("a"))
            for j, t in enumerate(words[:i]):
                if (mask[i] & mask[j]) == 0:
                    ans = max(ans, len(s) * len(t))
        return ans

    def run(self):
        # Time Complexity: O(n^2+S)
        # Space Complexity: O(n)

        assert self.maxProduct(['abcw', 'baz', 'foo', 'bar', 'xtfn', 'abcdef']) == 16
        assert self.maxProduct(['a', 'ab', 'abc', 'd', 'cd', 'bcd', 'abcd']) == 4
        assert self.maxProduct(['a', 'aa', 'aaa', 'aaaa']) == 0
