# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0075.Sort%20Colors


class Solution:
    def sortColors(self, nums: list[int]) -> None:
        i, j, k = -1, len(nums), 0
        while k < j:
            if nums[k] == 0:
                i += 1
                nums[i], nums[k] = nums[k], nums[i]
                k += 1
            elif nums[k] == 2:
                j -= 1
                nums[j], nums[k] = nums[k], nums[j]
            else:
                k += 1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        items = [2, 0, 2, 1, 1, 0]
        self.sortColors(items)
        assert items == [0, 0, 1, 1, 2, 2]
        items = [2, 0, 1]
        self.sortColors(items)
        assert items == [0, 1, 2]
