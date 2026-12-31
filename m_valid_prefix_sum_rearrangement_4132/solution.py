# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4100-4199/4132.Valid%20Prefix%20Sum%20Rearrangement


class Solution:
    def rearrangeArray(self, nums: list[int], k: int) -> list[int]:
        nums.sort()
        n = len(nums)
        s = 0
        for i, x in enumerate(nums):
            s += x
            if s < k:
                continue
            if s > k:
                break
            if i == n - 1 or nums[0] == nums[-1]:
                return []
            if nums[i] == nums[-1]:
                nums[i], nums[0] = nums[0], nums[i]
            nums[i], nums[-1] = nums[-1], nums[i]
        return nums

    def run(self):
        # Time Complexity: O(n·log(n))
        # Space Complexity: O(n)

        assert self.rearrangeArray([3, 1, 4, 2], 5) == [1, 2, 3, 4]
        assert self.rearrangeArray([1, 2, 3], 6) == []
