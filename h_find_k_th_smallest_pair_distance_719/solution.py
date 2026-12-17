class Solution:
    def smallestDistancePair(self, nums: list[int], k: int) -> int:
        a = sorted(nums)
        lo, hi = 0, a[-1] - a[0]
        while lo < hi:
            mid = (lo + hi) // 2
            left = count = 0
            for i, x in enumerate(a):
                while x - a[left] > mid:
                    left += 1
                count += i - left
            if count >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo

    def run(self):
        # Time Complexity: O(n log n + n log(range+1))
        # Space Complexity: O(n)

        assert self.smallestDistancePair([1, 3, 1], 1) == 0
        assert self.smallestDistancePair([1, 2, 5], 3) == 4
        assert self.smallestDistancePair([1, 1, 1], 2) == 0
