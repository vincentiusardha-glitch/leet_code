# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3728.Stable%20Subarrays%20With%20Equal%20Boundary%20and%20Interior%20Sum
from collections import defaultdict
from itertools import accumulate


class Solution:
    def countStableSubarrays(self, capacity: list[int]) -> int:
        s = list(accumulate(capacity, initial=0))
        n = len(capacity)
        ans = 0
        cnt = defaultdict(int)
        for r in range(2, n):
            l = r - 2
            cnt[(capacity[l], capacity[l] + s[l + 1])] += 1
            ans += cnt[(capacity[r], s[r])]
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.countStableSubarrays([9, 3, 3, 3, 9]) == 2
        assert self.countStableSubarrays([1, 2, 3, 4, 5]) == 0
        assert self.countStableSubarrays([-4, 4, 0, 0, -8, -4]) == 1
