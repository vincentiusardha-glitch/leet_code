# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0080.Remove%20Duplicates%20from%20Sorted%20Array%20II


class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k = 0
        for x in nums:
            if k < 2 or x != nums[k - 2]:
                nums[k] = x
                k += 1
        return k

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        nums = [1,1,1,2,2,3]
        assert self.removeDuplicates(nums) == 5 and nums[:5] == [1,1,2,2,3]
