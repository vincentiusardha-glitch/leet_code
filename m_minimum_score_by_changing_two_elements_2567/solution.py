# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2567.Minimum%20Score%20by%20Changing%20Two%20Elements


class Solution:
    def minimizeSum(self, nums: list[int]) -> int:
        nums.sort()
        a = abs(nums[-3] - nums[0])
        b = abs(nums[-2] - nums[1])
        c = abs(nums[-1] - nums[2])
        return min(a, b, c)

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(log(n))

        assert self.minimizeSum([1, 4, 7, 8, 5]) == 3
        assert self.minimizeSum([1, 4, 3]) == 0
