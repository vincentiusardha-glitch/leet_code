# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2934.Minimum%20Operations%20to%20Maximize%20Last%20Elements%20in%20Arrays


class Solution:
    def minOperations(self, nums1: list[int], nums2: list[int]) -> int:
        def f(x: int, y: int) -> int:
            cnt = 0
            for a, b in zip(nums1[:-1], nums2[:-1]):
                if a <= x and b <= y:
                    continue
                if not (a <= y and b <= x):
                    return -1
                cnt += 1
            return cnt

        a, b = f(nums1[-1], nums2[-1]), f(nums2[-1], nums1[-1])
        return -1 if a + b == -2 else min(a, b + 1)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minOperations([1, 2, 7], [4, 5, 3]) == 1
        assert self.minOperations([2, 3, 4, 5, 9], [8, 8, 4, 4, 4]) == 2
        assert self.minOperations([1, 5, 4], [2, 5, 3]) == -1
