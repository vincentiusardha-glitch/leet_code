# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1081.Smallest%20Subsequence%20of%20Distinct%20Characters


class Solution:
    def smallestSubsequence(self, s: str) -> str:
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
        return "".join(stk)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.smallestSubsequence('bcabc') == 'abc'
        assert self.smallestSubsequence('cbacdcbc') == 'acdb'
