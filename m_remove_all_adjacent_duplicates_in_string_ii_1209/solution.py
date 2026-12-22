# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1209.Remove%20All%20Adjacent%20Duplicates%20in%20String%20II


class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        stk = []
        for c in s:
            if stk and stk[-1][0] == c:
                stk[-1][1] = (stk[-1][1] + 1) % k
                if stk[-1][1] == 0:
                    stk.pop()
            else:
                stk.append([c, 1])
        ans = [c * v for c, v in stk]
        return "".join(ans)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.removeDuplicates('abcd', 2) == 'abcd'
        assert self.removeDuplicates('deeedbbcccbdaa', 3) == 'aa'
        assert self.removeDuplicates('pbbcggttciiippooaais', 2) == 'ps'
