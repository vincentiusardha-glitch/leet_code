# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0200-0299/0215.Kth%20Largest%20Element%20in%20an%20Array


class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        def quick_sort(l: int, r: int) -> int:
            if l == r:
                return nums[l]
            i, j = l - 1, r + 1
            x = nums[(l + r) >> 1]
            while i < j:
                while 1:
                    i += 1
                    if nums[i] >= x:
                        break
                while 1:
                    j -= 1
                    if nums[j] <= x:
                        break
                if i < j:
                    nums[i], nums[j] = nums[j], nums[i]
            if j < k:
                return quick_sort(j + 1, r)
            return quick_sort(l, j)

        n = len(nums)
        k = n - k
        return quick_sort(0, n - 1)

    def run(self):
        # Time Complexity: O(n) average, O(n^2) worst case
        # Space Complexity: O(n)

        assert self.findKthLargest([3, 2, 1, 5, 6, 4], 2) == 5
        assert self.findKthLargest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
