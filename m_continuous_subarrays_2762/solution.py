# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2762.Continuous%20Subarrays
from sortedcontainers import SortedList


class Solution:
    def continuousSubarrays(self, nums: list[int]) -> int:
        ans = i = 0
        sl = SortedList()
        for x in nums:
            sl.add(x)
            while sl[-1] - sl[0] > 2:
                sl.remove(nums[i])
                i += 1
            ans += len(sl)
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.continuousSubarrays([5, 4, 2, 4]) == 8
        assert self.continuousSubarrays([1, 2, 3]) == 6
