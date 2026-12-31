# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3983.Subsequence%20After%20One%20Replacement


class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)
        i0 = i1 = j = 0

        while i1 < m and j < n:
            if s[i1] == t[j]:
                i1 += 1
            i1 = max(i1, i0 + 1)

            if s[i0] == t[j]:
                i0 += 1

            j += 1

        return i1 == m

    def run(self):
        # Time Complexity: O(n+m)
        # Space Complexity: O(1)

        assert self.canMakeSubsequence('cat', 'chat') == True
        assert self.canMakeSubsequence('plane', 'apple') == False
