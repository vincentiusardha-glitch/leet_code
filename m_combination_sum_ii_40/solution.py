# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0040.Combination%20Sum%20II


class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        def dfs(i: int, s: int):
            if s == 0:
                ans.append(t[:])
                return
            if i >= len(candidates) or s < candidates[i]:
                return
            for j in range(i, len(candidates)):
                if j > i and candidates[j] == candidates[j - 1]:
                    continue
                t.append(candidates[j])
                dfs(j + 1, s - candidates[j])
                t.pop()

        candidates.sort()
        ans = []
        t = []
        dfs(0, target)
        return ans

    def run(self):
        # Time Complexity: O(n*2^n)
        # Space Complexity: O(n*2^n)

        assert sorted(self.combinationSum2([10,1,2,7,6,1,5], 8)) == [[1,1,6],[1,2,5],[1,7],[2,6]]
