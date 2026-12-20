# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0033.Search%20in%20Rotated%20Sorted%20Array


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        n = len(nums)
        left, right = 0, n - 1
        while left < right:
            mid = (left + right) >> 1
            if nums[0] <= nums[mid]:
                if nums[0] <= target <= nums[mid]:
                    right = mid
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[n - 1]:
                    left = mid + 1
                else:
                    right = mid
        return left if nums[left] == target else -1

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(1)

        assert self.search([4, 5, 6, 7, 0, 1, 2], 0) == 4
        assert self.search([4, 5, 6, 7, 0, 1, 2], 3) == -1
        assert self.search([1], 0) == -1
