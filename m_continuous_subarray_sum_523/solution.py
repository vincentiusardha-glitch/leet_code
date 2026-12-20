# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0500-0599/0523.Continuous%20Subarray%20Sum


class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        d = {0: -1}
        s = 0
        for i, x in enumerate(nums):
            s = (s + x) % k
            if s not in d:
                d[s] = i
            elif i - d[s] > 1:
                return True
        return False

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.checkSubarraySum([23, 2, 4, 6, 7], 6) == True
        assert self.checkSubarraySum([23, 2, 6, 4, 7], 6) == True
        assert self.checkSubarraySum([23, 2, 6, 4, 7], 13) == False
