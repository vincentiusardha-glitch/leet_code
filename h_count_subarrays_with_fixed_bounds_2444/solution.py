# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2444.Count%20Subarrays%20With%20Fixed%20Bounds


class Solution:
    def countSubarrays(self, nums: list[int], minK: int, maxK: int) -> int:
        j1 = j2 = k = -1
        ans = 0
        for i, v in enumerate(nums):
            if v < minK or v > maxK:
                k = i
            if v == minK:
                j1 = i
            if v == maxK:
                j2 = i
            ans += max(0, min(j1, j2) - k)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.countSubarrays([1, 3, 5, 2, 7, 5], 1, 5) == 2
        assert self.countSubarrays([1, 1, 1, 1], 1, 1) == 10
