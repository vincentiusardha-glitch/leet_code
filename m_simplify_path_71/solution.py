# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0071.Simplify%20Path


class Solution:
    def simplifyPath(self, path: str) -> str:
        stk = []
        for s in path.split('/'):
            if not s or s == '.':
                continue
            if s == '..':
                if stk:
                    stk.pop()
            else:
                stk.append(s)
        return '/' + '/'.join(stk)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.simplifyPath('/home/') == '/home'
        assert self.simplifyPath('/home//foo/') == '/home/foo'
        assert self.simplifyPath('/home/user/Documents/../Pictures') == '/home/user/Pictures'
        assert self.simplifyPath('/../') == '/'
        assert self.simplifyPath('/.../a/../b/c/../d/./') == '/.../b/d'
