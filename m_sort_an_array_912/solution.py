# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0912.Sort%20an%20Array
from random import randint


class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        def quick_sort(l, r):
            if l >= r:
                return
            x = nums[randint(l, r)]
            i, j, k = l - 1, r + 1, l
            while k < j:
                if nums[k] < x:
                    nums[i + 1], nums[k] = nums[k], nums[i + 1]
                    i, k = i + 1, k + 1
                elif nums[k] > x:
                    j -= 1
                    nums[j], nums[k] = nums[k], nums[j]
                else:
                    k = k + 1
            quick_sort(l, i)
            quick_sort(j, r)

        quick_sort(0, len(nums) - 1)
        return nums

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.sortArray([5, 2, 3, 1]) == [1, 2, 3, 5]
        assert self.sortArray([5, 1, 1, 2, 0, 0]) == [0, 0, 1, 1, 2, 5]
