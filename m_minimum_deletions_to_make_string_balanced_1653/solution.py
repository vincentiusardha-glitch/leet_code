# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1653.Minimum%20Deletions%20to%20Make%20String%20Balanced


class Solution:
    def minimumDeletions(self, s: str) -> int:
        n = len(s)
        f = [0] * (n + 1)
        b = 0
        for i, c in enumerate(s, 1):
            if c == 'b':
                f[i] = f[i - 1]
                b += 1
            else:
                f[i] = min(f[i - 1] + 1, b)
        return f[n]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minimumDeletions('aababbab') == 2
        assert self.minimumDeletions('bbaaaaabb') == 2
