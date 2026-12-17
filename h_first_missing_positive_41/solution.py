class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        for i in range(len(nums)):
            while 1 <= nums[i] <= len(nums):
                j = nums[i] - 1
                if nums[j] == nums[i]:
                    break
                nums[i], nums[j] = nums[j], nums[i]
        for i, x in enumerate(nums, 1):
            if x != i:
                return i
        return len(nums) + 1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.firstMissingPositive([3, 4, -1, 1]) == 2
        assert self.firstMissingPositive([1, 2, 0]) == 3
        assert self.firstMissingPositive([1, 1]) == 2
