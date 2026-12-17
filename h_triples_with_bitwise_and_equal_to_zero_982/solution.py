class Solution:
    def countTriplets(self, nums: list[int]) -> int:
        bits = max(nums).bit_length()
        size = 1 << bits
        supersets = [0] * size
        for x in nums:
            supersets[x] += 1
        for i in range(bits):
            bit = 1 << i
            for mask in range(size):
                if not mask & bit:
                    supersets[mask] += supersets[mask | bit]
        # Exclude triples sharing at least one set bit by inclusion-exclusion.
        return sum(
            (-1 if mask.bit_count() % 2 else 1) * count**3
            for mask, count in enumerate(supersets)
        )

    def run(self):
        # Time Complexity: O(n + B * 2^B for B bits)
        # Space Complexity: O(2^B)

        assert self.countTriplets([2, 1, 3]) == 12
        assert self.countTriplets([0, 0]) == 8
        assert self.countTriplets([1, 1, 1]) == 0
        assert self.countTriplets([0, 1]) == 7
