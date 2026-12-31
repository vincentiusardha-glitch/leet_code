# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3200-3299/3271.Hash%20Divided%20String


class Solution:
    def stringHash(self, s: str, k: int) -> str:
        ans = []
        for i in range(0, len(s), k):
            t = 0
            for j in range(i, i + k):
                t += ord(s[j]) - ord("a")
            hashedChar = t % 26
            ans.append(chr(ord("a") + hashedChar))
        return "".join(ans)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.stringHash('abcd', 2) == 'bf'
        assert self.stringHash('mxz', 3) == 'i'
