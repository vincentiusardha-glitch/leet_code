# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0046.Permutations


class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        def dfs(i: int):
            if i >= n:
                ans.append(t[:])
                return
            for j, x in enumerate(nums):
                if not vis[j]:
                    vis[j] = True
                    t[i] = x
                    dfs(i + 1)
                    vis[j] = False

        n = len(nums)
        vis = [False] * n
        t = [0] * n
        ans = []
        dfs(0)
        return ans

    def run(self):
        # Time Complexity: O(n*n!)
        # Space Complexity: O(n*n!)

        assert sorted(self.permute([1, 2, 3])) == sorted([[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]])
        assert sorted(self.permute([0, 1])) == sorted([[0, 1], [1, 0]])
        assert sorted(self.permute([1])) == sorted([[1]])
