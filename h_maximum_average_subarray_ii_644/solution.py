class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        lo, hi = min(nums), max(nums)
        while hi - lo > 1e-6:
            mid = (lo + hi) / 2
            prefix = earlier = minimum = 0
            for i, x in enumerate(nums):
                prefix += x - mid
                if i >= k:
                    earlier += nums[i - k] - mid
                    minimum = min(minimum, earlier)
                if i + 1 >= k and prefix >= minimum:
                    lo = mid
                    break
            else:
                hi = mid
        return lo

    def run(self):
        # Time Complexity: O(n log(range * 10^6 + 2))
        # Space Complexity: O(1)

        assert abs(self.findMaxAverage([1, 12, -5, -6, 50, 3], 4) - 12.75) < 1e-5
        assert abs(self.findMaxAverage([-3, -1], 1) + 1) < 1e-5
