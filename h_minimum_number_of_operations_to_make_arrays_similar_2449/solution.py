# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2449.Minimum%20Number%20of%20Operations%20to%20Make%20Arrays%20Similar


class Solution:
    def makeSimilar(self, nums: list[int], target: list[int]) -> int:
        nums.sort(key=lambda x: (x & 1, x))
        target.sort(key=lambda x: (x & 1, x))
        return sum(abs(a - b) for a, b in zip(nums, target)) // 4

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.makeSimilar([8, 12, 6], [2, 14, 10]) == 2
        assert self.makeSimilar([1, 2, 5], [4, 1, 3]) == 1
        assert self.makeSimilar([1, 1, 1, 1, 1], [1, 1, 1, 1, 1]) == 0
