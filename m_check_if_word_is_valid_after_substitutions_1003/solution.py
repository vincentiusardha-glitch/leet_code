# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1003.Check%20If%20Word%20Is%20Valid%20After%20Substitutions


class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 3:
            return False
        t = []
        for c in s:
            t.append(c)
            if ''.join(t[-3:]) == 'abc':
                t[-3:] = []
        return not t

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.isValid('aabcbc') == True
        assert self.isValid('abcabcababcc') == True
        assert self.isValid('abccba') == False
