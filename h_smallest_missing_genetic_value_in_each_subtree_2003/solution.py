# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2003.Smallest%20Missing%20Genetic%20Value%20in%20Each%20Subtree


class Solution:
    def smallestMissingValueSubtree(
        self, parents: list[int], nums: list[int]
    ) -> list[int]:
        def dfs(i: int):
            if vis[i]:
                return
            vis[i] = True
            if nums[i] < len(has):
                has[nums[i]] = True
            for j in g[i]:
                dfs(j)

        n = len(nums)
        ans = [1] * n
        g = [[] for _ in range(n)]
        idx = -1
        for i, p in enumerate(parents):
            if i:
                g[p].append(i)
            if nums[i] == 1:
                idx = i
        if idx == -1:
            return ans
        vis = [False] * n
        has = [False] * (n + 2)
        i = 2
        while idx != -1:
            dfs(idx)
            while has[i]:
                i += 1
            ans[idx] = i
            idx = parents[idx]
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.smallestMissingValueSubtree([-1, 0, 0, 2], [1, 2, 3, 4]) == [
            5,
            1,
            1,
            1,
        ]
        assert self.smallestMissingValueSubtree(
            [-1, 0, 1, 0, 3, 3], [5, 4, 6, 2, 1, 3]
        ) == [7, 1, 1, 4, 2, 1]
        assert self.smallestMissingValueSubtree(
            [-1, 2, 3, 0, 2, 4, 1], [2, 3, 4, 5, 6, 7, 8]
        ) == [1, 1, 1, 1, 1, 1, 1]
