class Solution:
    def countGoodArrays(self, nums: list[int]) -> int:
        mod = 10**9 + 7
        width = max(nums) + 2
        counts = [0] * width
        for i, limit in enumerate(nums):
            next_counts = [0] * width
            for x in range(1, limit + 1):
                next_counts[x] = (counts[x - 1] + counts[x] + counts[x + 1]) % mod if i else 1
            counts = next_counts
        return sum(counts) % mod

    def run(self) -> None:
        # Time Complexity: O(n * max(nums))
        # Space Complexity: O(max(nums))

        assert self.countGoodArrays([1, 100, 3]) == 5
        assert self.countGoodArrays([100, 1, 2]) == 4
        assert self.countGoodArrays([2, 100, 2]) == 9
        assert self.countGoodArrays([100]) == 100
