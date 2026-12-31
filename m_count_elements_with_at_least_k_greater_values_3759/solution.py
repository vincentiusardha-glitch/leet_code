# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3759.Count%20Elements%20With%20at%20Least%20K%20Greater%20Values


class Solution:
    def countElements(self, nums: list[int], k: int) -> int:
        n = len(nums)
        if k == 0:
            return n
        nums.sort()
        return sum(nums[n - k] > nums[i] for i in range(n - k))

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(log(n))

        assert self.countElements([3, 1, 2], 1) == 2
        assert self.countElements([5, 5, 5], 2) == 0
