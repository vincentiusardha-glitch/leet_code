# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4100-4199/4131.Decrypt%20the%20Message


class Solution:
    def decryptMessage(self, s: str) -> str:
        ans = []
        for w in s.split():
            i = w.find("#")
            x = int(w[i + 1 :])
            t = []
            for c in w[:i]:
                t.append(chr(ord("a") + (ord(c) - ord("a") - x % 26 + 26) % 26))
            ans.append("".join(t))
        return " ".join(ans)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.decryptMessage('abc#1') == 'zab'
        assert self.decryptMessage('az#2 bcd#27') == 'yx abc'
