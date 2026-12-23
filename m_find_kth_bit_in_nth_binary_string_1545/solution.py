# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1545.Find%20Kth%20Bit%20in%20Nth%20Binary%20String


class Solution:
    def findKthBit(self, n: int, k: int) -> str:
        def dfs(n: int, k: int) -> int:
            if k == 1:
                return 0
            if (k & (k - 1)) == 0:
                return 1
            m = 1 << n
            if k * 2 < m - 1:
                return dfs(n - 1, k)
            return dfs(n - 1, m - k) ^ 1

        return str(dfs(n, k))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.findKthBit(3, 1) == '0'
        assert self.findKthBit(4, 11) == '1'
