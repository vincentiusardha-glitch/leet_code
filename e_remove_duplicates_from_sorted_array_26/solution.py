class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if 1 <= len(nums) <= 3 * 10**4:
            seen = []
            for i, n in enumerate(nums):
                if n in seen:
                    nums[i] = 101
                    continue
                seen.append(n)
            nums.sort()
            return len(seen)

    def run(self):
        test_case = [
            ([1,1,2],[1,2],2),
            ([0,0,1,1,1,2,2,3,3,4],[0,1,2,3,4],5)
        ]
        for nums, expectedNums, result in test_case:
            k = self.removeDuplicates(nums)
            assert k == len(expectedNums)
            for i in range(len(expectedNums)):
                assert nums[i] == expectedNums[i]