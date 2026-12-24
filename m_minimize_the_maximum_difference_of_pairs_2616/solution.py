# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2600-2699/2616.Minimize%20the%20Maximum%20Difference%20of%20Pairs
from bisect import bisect_left


class Solution:
    def minimizeMax(self, nums: list[int], p: int) -> int:
        def check(diff: int) -> bool:
            cnt = i = 0
            while i < len(nums) - 1:
                if nums[i + 1] - nums[i] <= diff:
                    cnt += 1
                    i += 2
                else:
                    i += 1
            return cnt >= p

        nums.sort()
        return bisect_left(range(nums[-1] - nums[0] + 1), True, key=check)

    def run(self):
        # Time Complexity: O(n(log(n)+log(m)))
        # Space Complexity: O(1)

        assert self.minimizeMax([10, 1, 2, 7, 1, 3], 2) == 1
        assert self.minimizeMax([4, 2, 1, 2], 1) == 0
