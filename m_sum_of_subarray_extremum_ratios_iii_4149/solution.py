class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        total = streak = 0
        for i, value in enumerate(nums):
            streak = streak + 1 if i and value == nums[i - 1] else 1
            total += streak
        return total

    def run(self) -> None:
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.extremumRatioSum([2, 2, 5]) == 4
        assert self.extremumRatioSum([4, 8]) == 2
        assert self.extremumRatioSum([1] * 100000) == 5000050000
