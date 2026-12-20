# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0500-0599/0525.Contiguous%20Array


class Solution:
    def findMaxLength(self, nums: list[int]) -> int:
        d = {0: -1}
        ans = s = 0
        for i, x in enumerate(nums):
            s += 1 if x else -1
            if s in d:
                ans = max(ans, i - d[s])
            else:
                d[s] = i
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.findMaxLength([0, 1]) == 2
        assert self.findMaxLength([0, 1, 0]) == 2
        assert self.findMaxLength([0, 1, 1, 1, 1, 1, 0, 0, 0]) == 6
