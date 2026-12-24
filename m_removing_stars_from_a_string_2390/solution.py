# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2390.Removing%20Stars%20From%20a%20String


class Solution:
    def removeStars(self, s: str) -> str:
        ans = []
        for c in s:
            if c == '*':
                ans.pop()
            else:
                ans.append(c)
        return ''.join(ans)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.removeStars('leet**cod*e') == 'lecoe'
        assert self.removeStars('erase*****') == ''
