# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2576.Find%20the%20Maximum%20Number%20of%20Marked%20Indices


class Solution:
    def maxNumOfMarkedIndices(self, nums: list[int]) -> int:
        nums.sort()
        i, n = 0, len(nums)
        for x in nums[(n + 1) // 2 :]:
            if nums[i] * 2 <= x:
                i += 1
        return i * 2

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(log(n))

        assert self.maxNumOfMarkedIndices([3, 5, 2, 4]) == 2
        assert self.maxNumOfMarkedIndices([9, 2, 5, 4]) == 4
        assert self.maxNumOfMarkedIndices([7, 6, 8]) == 0
