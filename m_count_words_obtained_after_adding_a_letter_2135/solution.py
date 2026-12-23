# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2135.Count%20Words%20Obtained%20After%20Adding%20a%20Letter


class Solution:
    def wordCount(self, startWords: list[str], targetWords: list[str]) -> int:
        s = {sum(1 << (ord(c) - 97) for c in w) for w in startWords}
        ans = 0
        for w in targetWords:
            x = sum(1 << (ord(c) - 97) for c in w)
            for c in w:
                if x ^ (1 << (ord(c) - 97)) in s:
                    ans += 1
                    break
        return ans

    def run(self):
        # Time Complexity: O(n|Sigma|)
        # Space Complexity: O(n)

        assert self.wordCount(['ant', 'act', 'tack'], ['tack', 'act', 'acti']) == 2
        assert self.wordCount(['ab', 'a'], ['abc', 'abcd']) == 1
