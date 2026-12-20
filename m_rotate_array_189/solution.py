# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0100-0199/0189.Rotate%20Array


class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        def reverse(i: int, j: int):
            while i < j:
                nums[i], nums[j] = nums[j], nums[i]
                i, j = i + 1, j - 1

        n = len(nums)
        k %= n
        reverse(0, n - 1)
        reverse(0, k - 1)
        reverse(k, n - 1)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        items = [1, 2, 3, 4, 5, 6, 7]
        self.rotate(items, 3)
        assert items == [5, 6, 7, 1, 2, 3, 4]
        items = [-1, -100, 3, 99]
        self.rotate(items, 2)
        assert items == [3, 99, -1, -100]
