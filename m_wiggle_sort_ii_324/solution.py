# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0300-0399/0324.Wiggle%20Sort%20II


class Solution:
    def wiggleSort(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        arr = sorted(nums)
        n = len(arr)
        i, j = (n - 1) >> 1, n - 1
        for k in range(n):
            if k % 2 == 0:
                nums[k] = arr[i]
                i -= 1
            else:
                nums[k] = arr[j]
                j -= 1

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        nums = [1,5,1,1,6,4]
        self.wiggleSort(nums)
        assert sorted(nums) == [1,1,1,4,5,6]
        assert all((a < b if i % 2 == 0 else a > b) for i,(a,b) in enumerate(zip(nums, nums[1:])))
