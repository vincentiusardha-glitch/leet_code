# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1233.Remove%20Sub-Folders%20from%20the%20Filesystem


class Solution:
    def removeSubfolders(self, folder: list[str]) -> list[str]:
        folder.sort()
        ans = [folder[0]]
        for f in folder[1:]:
            m, n = len(ans[-1]), len(f)
            if m >= n or not (ans[-1] == f[:m] and f[m] == '/'):
                ans.append(f)
        return ans

    def run(self):
        # Time Complexity: O(n*L*log(n))
        # Space Complexity: O(n)

        assert self.removeSubfolders(['/a', '/a/b', '/c/d', '/c/d/e', '/c/f']) == ['/a', '/c/d', '/c/f']
        assert self.removeSubfolders(['/a', '/a/b/c', '/a/b/d']) == ['/a']
        assert self.removeSubfolders(['/a/b/c', '/a/b/ca', '/a/b/d']) == ['/a/b/c', '/a/b/ca', '/a/b/d']
