# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3500-3599/3513.Number%20of%20Unique%20XOR%20Triplets%20I


class Solution:
    def uniqueXorTriplets(self, nums: list[int]) -> int:
        n = len(nums)
        return n if n <= 2 else 1 << n.bit_length()

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.uniqueXorTriplets([1, 2]) == 2
        assert self.uniqueXorTriplets([3, 1, 2]) == 4
