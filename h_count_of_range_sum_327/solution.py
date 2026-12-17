from itertools import accumulate
from heapq import merge


class Solution:
    def countRangeSum(self, nums: list[int], lower: int, upper: int) -> int:
        prefix = list(accumulate(nums, initial=0))

        def count(lo: int, hi: int) -> int:
            if hi - lo <= 1:
                return 0
            mid = (lo + hi) // 2
            total = count(lo, mid) + count(mid, hi)
            left = right = mid
            for x in prefix[lo:mid]:
                while left < hi and prefix[left] - x < lower:
                    left += 1
                while right < hi and prefix[right] - x <= upper:
                    right += 1
                total += right - left
            prefix[lo:hi] = merge(prefix[lo:mid], prefix[mid:hi])
            return total

        return count(0, len(prefix))

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.countRangeSum([-2, 5, -1], -2, 2) == 3
        assert self.countRangeSum([0, 0], 0, 0) == 3
        assert self.countRangeSum([1, 2], 5, 6) == 0
