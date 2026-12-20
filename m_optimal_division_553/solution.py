# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0500-0599/0553.Optimal%20Division


class Solution:
    def optimalDivision(self, nums: list[int]) -> str:
        n = len(nums)
        if n == 1:
            return str(nums[0])
        if n == 2:
            return f'{nums[0]}/{nums[1]}'
        return f'{nums[0]}/({"/".join(map(str, nums[1:]))})'

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.optimalDivision([1000, 100, 10, 2]) == '1000/(100/10/2)'
        assert self.optimalDivision([2, 3, 4]) == '2/(3/4)'
