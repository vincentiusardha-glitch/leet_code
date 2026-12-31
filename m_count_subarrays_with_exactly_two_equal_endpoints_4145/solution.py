class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        # Every occurrence after the first pairs with its immediate predecessor.
        return len(nums) - len(set(nums))

    def run(self) -> None:
        # Time Complexity: O(n) expected
        # Space Complexity: O(n)

        assert self.countSubarrays([1, 2, 1, 2, 1]) == 3
        assert self.countSubarrays([2, 2, 2]) == 2
        assert self.countSubarrays([1, 2, 3]) == 0
