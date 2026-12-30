# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3300-3399/3302.Find%20the%20Lexicographically%20Smallest%20Valid%20Sequence


class Solution:
    def validSequence(self, word1: str, word2: str) -> list[int]:
        m, n = len(word1), len(word2)
        suf = [0] * (m + 1)
        suf[m] = n
        j = n - 1
        for i in range(m - 1, -1, -1):
            if j >= 0 and word1[i] == word2[j]:
                j -= 1
            suf[i] = j + 1

        ans = []
        changed = False
        j = 0
        for i, c in enumerate(word1):
            if c == word2[j] or (not changed and suf[i + 1] <= j + 1):
                if c != word2[j]:
                    changed = True
                ans.append(i)
                j += 1
                if j == n:
                    return ans
        return []

    def run(self):
        # Time Complexity: O(m+n)
        # Space Complexity: O(m)

        assert self.validSequence('vbcca', 'abc') == [0, 1, 2]
        assert self.validSequence('bacdc', 'abc') == [1, 2, 4]
        assert self.validSequence('aaaaaa', 'aaabc') == []
        assert self.validSequence('abc', 'ab') == [0, 1]
