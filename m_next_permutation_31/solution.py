# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0031.Next%20Permutation


class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        n = len(nums)
        i = next((i for i in range(n - 2, -1, -1) if nums[i] < nums[i + 1]), -1)
        if ~i:
            j = next((j for j in range(n - 1, i, -1) if nums[j] > nums[i]))
            nums[i], nums[j] = nums[j], nums[i]
        nums[i + 1 :] = nums[i + 1 :][::-1]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        items = [1, 2, 3]
        self.nextPermutation(items)
        assert items == [1, 3, 2]
        items = [3, 2, 1]
        self.nextPermutation(items)
        assert items == [1, 2, 3]
        items = [1, 1, 5]
        self.nextPermutation(items)
        assert items == [1, 5, 1]
