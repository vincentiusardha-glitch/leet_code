class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        for i in range(len(nums)):
           if nums[i] >= target: return i
        return len(nums)

    def run(self):
        test_case = [
            ([1,3,5,6],5,2),
            ([1,3,5,6],2,1),
            ([1,3,5,6],7,4)
        ]

        for nums, target, result in test_case:
            assert self.searchInsert(nums, target) == result