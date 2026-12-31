# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3862.Find%20the%20Smallest%20Balanced%20Index


class Solution:
    def smallestBalancedIndex(self, nums: list[int]) -> int:
        s = sum(nums)
        p = 1
        for i in range(len(nums) - 1, -1, -1):
            s -= nums[i]
            if s == p:
                return i
            p *= nums[i]
            if p >= s:
                break
        return -1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.smallestBalancedIndex([2, 1, 2]) == 1
        assert self.smallestBalancedIndex([2, 8, 2, 2, 5]) == 2
        assert self.smallestBalancedIndex([1]) == -1
