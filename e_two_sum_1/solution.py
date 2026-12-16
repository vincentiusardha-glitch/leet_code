class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        complement = {}
        for i, n in enumerate(nums):
            compl = target - n
            if compl in complement:
                return [complement[compl], i]
            complement[n] = i
        return []

    def run(self):
        test_case = [
            ([2,7,11,15], 9, [0,1]),
            ([3,2,4], 6, [1,2]),
            ([3,3], 6, [0,1]),
        ]
        for nums, target, result in test_case:
            assert self.twoSum(nums, target) == result