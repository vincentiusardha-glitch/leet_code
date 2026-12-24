# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3000-3099/3035.Maximum%20Palindromes%20After%20Operations


class Solution:
    def maxPalindromesAfterOperations(self, words: list[str]) -> int:
        s = mask = 0
        for w in words:
            s += len(w)
            for c in w:
                mask ^= 1 << (ord(c) - ord("a"))
        s -= mask.bit_count()
        words.sort(key=len)
        ans = 0
        for w in words:
            s -= len(w) // 2 * 2
            if s < 0:
                break
            ans += 1
        return ans

    def run(self):
        # Time Complexity: O(L+n*log(n))
        # Space Complexity: O(n)

        assert self.maxPalindromesAfterOperations(['abbb', 'ba', 'aa']) == 3
        assert self.maxPalindromesAfterOperations(['abc', 'ab']) == 2
        assert self.maxPalindromesAfterOperations(['cd', 'ef', 'a']) == 1
