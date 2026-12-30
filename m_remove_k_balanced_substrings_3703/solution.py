# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3703.Remove%20K-Balanced%20Substrings


class Solution:
    def removeSubstring(self, s: str, k: int) -> str:
        stk = []
        for c in s:
            if stk and stk[-1][0] == c:
                stk[-1][1] += 1
            else:
                stk.append([c, 1])
            if c == ")" and len(stk) > 1 and stk[-1][1] == k and stk[-2][1] >= k:
                stk.pop()
                stk[-1][1] -= k
                if stk[-1][1] == 0:
                    stk.pop()
        return "".join(c * v for c, v in stk)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.removeSubstring('(())', 1) == ''
        assert self.removeSubstring('(()(', 1) == '(('
        assert self.removeSubstring('((()))()()()', 3) == '()()()'
