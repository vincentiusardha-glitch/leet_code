# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0852.Peak%20Index%20in%20a%20Mountain%20Array


class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        left, right = 1, len(arr) - 2
        while left < right:
            mid = (left + right) >> 1
            if arr[mid] > arr[mid + 1]:
                right = mid
            else:
                left = mid + 1
        return left

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(1)

        assert self.peakIndexInMountainArray([0, 1, 0]) == 1
        assert self.peakIndexInMountainArray([0, 2, 1, 0]) == 1
        assert self.peakIndexInMountainArray([0, 10, 5, 2]) == 1
