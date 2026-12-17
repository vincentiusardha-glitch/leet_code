class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        lo, hi = max(nums), sum(nums)
        while lo < hi:
            limit = (lo + hi) // 2
            groups = 1
            current = 0
            for x in nums:
                if current + x > limit:
                    current = 0
                    groups += 1
                current += x
            if groups <= k:
                hi = limit
            else:
                lo = limit + 1
        return lo

    def run(self):
        # Time Complexity: O(n log(sum(nums)+2))
        # Space Complexity: O(1)

        assert self.splitArray([7, 2, 5, 10, 8], 2) == 18
        assert self.splitArray([1, 2, 3], 3) == 3
        assert self.splitArray([0, 0], 1) == 0
