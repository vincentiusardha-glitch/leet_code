# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0915.Partition%20Array%20into%20Disjoint%20Intervals
from math import inf


class Solution:
    def partitionDisjoint(self, nums: list[int]) -> int:
        n = len(nums)
        mi = [inf] * (n + 1)
        for i in range(n - 1, -1, -1):
            mi[i] = min(nums[i], mi[i + 1])
        mx = 0
        for i, v in enumerate(nums, 1):
            mx = max(mx, v)
            if mx <= mi[i]:
                return i

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.partitionDisjoint([5, 0, 3, 8, 6]) == 3
        assert self.partitionDisjoint([1, 1, 1, 0, 6, 12]) == 4
