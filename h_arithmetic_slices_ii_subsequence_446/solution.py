class Solution:
    def numberOfArithmeticSlices(self, nums: list[int]) -> int:
        dp = [{} for _ in nums]
        result = 0
        for i, x in enumerate(nums):
            for j in range(i):
                diff = x - nums[j]
                count = dp[j].get(diff, 0)
                result += count
                dp[i][diff] = dp[i].get(diff, 0) + count + 1
        return result

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n^2)

        assert self.numberOfArithmeticSlices([2, 4, 6, 8, 10]) == 7
        assert self.numberOfArithmeticSlices([7, 7, 7, 7]) == 5
        assert self.numberOfArithmeticSlices([1, 2]) == 0
