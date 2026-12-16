class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        temp = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[temp] = nums[i]
                temp += 1
        for i in range(temp, len(nums)):
            nums[i] = None
        return temp


    def run(self):
        test_case = [
            ([3, 2, 2, 3], [2, 2], 3, 2),
            ([0,1,2,2,3,0,4,2], [0, 0, 1, 3, 4], 2, 5),
        ]
        for nums, expectedNums, val, result in test_case:
            k = self.removeElement(nums, val)
            assert k == len(expectedNums)
            nums[:k] = sorted(nums[:k])
            for i in range(len(expectedNums)):
                assert nums[i] == expectedNums[i]

