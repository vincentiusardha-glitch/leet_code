# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3000-3099/3012.Minimize%20Length%20of%20Array%20Using%20Operations


class Solution:
    def minimumArrayLength(self, nums: list[int]) -> int:
        mi = min(nums)
        if any(x % mi for x in nums):
            return 1
        return (nums.count(mi) + 1) // 2

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minimumArrayLength([1, 4, 3, 1]) == 1
        assert self.minimumArrayLength([5, 5, 5, 10, 5]) == 2
        assert self.minimumArrayLength([2, 3, 4]) == 1
