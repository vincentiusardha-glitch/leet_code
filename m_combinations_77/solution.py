# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0077.Combinations


class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        def dfs(i: int):
            if len(t) == k:
                ans.append(t[:])
                return
            if i > n:
                return
            t.append(i)
            dfs(i + 1)
            t.pop()
            dfs(i + 1)

        ans = []
        t = []
        dfs(1)
        return ans

    def run(self):
        # Time Complexity: O(k*C(n,k))
        # Space Complexity: O(k*C(n,k))

        assert sorted(self.combine(4, 2)) == sorted([[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]])
        assert sorted(self.combine(1, 1)) == sorted([[1]])
