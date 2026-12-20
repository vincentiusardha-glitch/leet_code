# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0081.Search%20in%20Rotated%20Sorted%20Array%20II


class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        n = len(nums)
        l, r = 0, n - 1
        while l < r:
            mid = (l + r) >> 1
            if nums[mid] > nums[r]:
                if nums[l] <= target <= nums[mid]:
                    r = mid
                else:
                    l = mid + 1
            elif nums[mid] < nums[r]:
                if nums[mid] < target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid
            else:
                r -= 1
        return nums[l] == target

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.search([2, 5, 6, 0, 0, 1, 2], 0) == True
        assert self.search([2, 5, 6, 0, 0, 1, 2], 3) == False
