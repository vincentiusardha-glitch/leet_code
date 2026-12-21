# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0955.Delete%20Columns%20to%20Make%20Sorted%20II


class Solution:
    def minDeletionSize(self, strs: list[str]) -> int:
        n = len(strs)
        m = len(strs[0])
        st = [False] * (n - 1)
        ans = 0
        for j in range(m):
            must_del = False
            for i in range(n - 1):
                if not st[i] and strs[i][j] > strs[i + 1][j]:
                    must_del = True
                    break
            if must_del:
                ans += 1
            else:
                for i in range(n - 1):
                    if not st[i] and strs[i][j] < strs[i + 1][j]:
                        st[i] = True
        return ans

    def run(self):
        # Time Complexity: O(n*m)
        # Space Complexity: O(m)

        assert self.minDeletionSize(['ca', 'bb', 'ac']) == 1
        assert self.minDeletionSize(['xc', 'yb', 'za']) == 0
        assert self.minDeletionSize(['zyx', 'wvu', 'tsr']) == 3
