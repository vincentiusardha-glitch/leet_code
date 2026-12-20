# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0500-0599/0565.Array%20Nesting


class Solution:
    def arrayNesting(self, nums: list[int]) -> int:
        n = len(nums)
        vis = [False] * n
        res = 0
        for i in range(n):
            if vis[i]:
                continue
            cur, m = nums[i], 1
            vis[cur] = True
            while nums[cur] != nums[i]:
                cur = nums[cur]
                m += 1
                vis[cur] = True
            res = max(res, m)
        return res

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.arrayNesting([5, 4, 0, 3, 1, 6, 2]) == 4
        assert self.arrayNesting([0, 1, 2]) == 1
