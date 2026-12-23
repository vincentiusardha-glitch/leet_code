# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1663.Smallest%20String%20With%20A%20Given%20Numeric%20Value


class Solution:
    def getSmallestString(self, n: int, k: int) -> str:
        ans = ['a'] * n
        i, d = n - 1, k - n
        while d > 25:
            ans[i] = 'z'
            d -= 25
            i -= 1
        ans[i] = chr(ord(ans[i]) + d)
        return ''.join(ans)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.getSmallestString(3, 27) == 'aay'
        assert self.getSmallestString(5, 73) == 'aaszz'
