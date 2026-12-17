class Solution:
    def findMin(self, nums: list[int]) -> int:
        left, right = 0, len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            elif nums[mid] < nums[right]:
                right = mid
            else:
                right -= 1
        return nums[left]

    def run(self):
        # Time Complexity: O(n) worst case with duplicates
        # Space Complexity: O(1)

        assert self.findMin([2, 2, 2, 0, 1, 2]) == 0
        assert self.findMin([3, 3, 3]) == 3
        assert self.findMin([1, 2, 3]) == 1
