# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3644.Maximum%20K%20to%20Sort%20a%20Permutation


class Solution:
    def sortPermutation(self, nums: list[int]) -> int:
        ans = -1
        for i, x in enumerate(nums):
            if i != x:
                ans &= x
        return max(ans, 0)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.sortPermutation([0, 3, 2, 1]) == 1
        assert self.sortPermutation([0, 1, 3, 2]) == 2
        assert self.sortPermutation([3, 2, 1, 0]) == 0
