# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0300-0399/0316.Remove%20Duplicate%20Letters


class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        last = {c: i for i, c in enumerate(s)}
        stk = []
        vis = set()
        for i, c in enumerate(s):
            if c in vis:
                continue
            while stk and stk[-1] > c and last[stk[-1]] > i:
                vis.remove(stk.pop())
            stk.append(c)
            vis.add(c)
        return ''.join(stk)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.removeDuplicateLetters('bcabc') == 'abc'
        assert self.removeDuplicateLetters('cbacdcbc') == 'acdb'
