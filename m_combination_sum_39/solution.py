# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0039.Combination%20Sum


class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        def dfs(i: int, s: int):
            if s == 0:
                ans.append(t[:])
                return
            if s < candidates[i]:
                return
            for j in range(i, len(candidates)):
                t.append(candidates[j])
                dfs(j, s - candidates[j])
                t.pop()

        candidates.sort()
        t = []
        ans = []
        dfs(0, target)
        return ans

    def run(self):
        # Time Complexity: O(n^(T/min+1))
        # Space Complexity: O(T*n^(T/min))

        assert sorted(self.combinationSum([2, 3, 6, 7], 7)) == sorted([[2, 2, 3], [7]])
        assert sorted(self.combinationSum([2, 3, 5], 8)) == sorted([[2, 2, 2, 2], [2, 3, 3], [3, 5]])
        assert sorted(self.combinationSum([2], 1)) == sorted([])
