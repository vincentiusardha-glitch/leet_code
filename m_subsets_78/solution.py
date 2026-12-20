# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0078.Subsets


class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        def dfs(i: int):
            if i == len(nums):
                ans.append(t[:])
                return
            dfs(i + 1)
            t.append(nums[i])
            dfs(i + 1)
            t.pop()

        ans = []
        t = []
        dfs(0)
        return ans

    def run(self):
        # Time Complexity: O(n*2^n)
        # Space Complexity: O(n*2^n)

        assert sorted(self.subsets([1, 2, 3])) == sorted([[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]])
        assert sorted(self.subsets([0])) == sorted([[], [0]])
