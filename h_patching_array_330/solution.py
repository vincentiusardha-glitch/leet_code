class Solution:
    def minPatches(self, nums: list[int], n: int) -> int:
        # Every sum below missing is already reachable.
        missing = 1
        i = patches = 0
        while missing <= n:
            if i < len(nums) and nums[i] <= missing:
                missing += nums[i]
                i += 1
            else:
                missing *= 2
                patches += 1
        return patches

    def run(self):
        # Time Complexity: O(len(nums) + log n)
        # Space Complexity: O(1)

        assert self.minPatches([1, 3], 6) == 1
        assert self.minPatches([1, 2, 2], 5) == 0
        assert self.minPatches([1, 5, 10], 20) == 2
