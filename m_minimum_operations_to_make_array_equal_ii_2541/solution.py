# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2541.Minimum%20Operations%20to%20Make%20Array%20Equal%20II


class Solution:
    def minOperations(self, nums1: list[int], nums2: list[int], k: int) -> int:
        a = b = 0
        for x, y in zip(nums1, nums2):
            if x == y:
                continue
            if k == 0 or (x - y) % k:
                return -1
            t = (x - y) // k
            if t < 0:
                a += -t
            else:
                b += t
        return a if a == b else -1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minOperations([4, 3, 1, 4], [1, 3, 7, 1], 3) == 2
        assert self.minOperations([3, 8, 5, 2], [2, 4, 1, 6], 1) == -1
