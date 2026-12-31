# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4094.Count%20Frequency%20Staircase%20Subarrays%20I
from collections import defaultdict


class Solution:
    def countStaircase(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            orders = {}
            cnt = defaultdict(int)
            ok = 0
            for j in range(i, n):
                x = nums[j]
                if x not in orders:
                    orders[x] = len(orders) + 1
                cnt[x] += 1
                if cnt[x] > orders[x]:
                    break
                if cnt[x] == orders[x]:
                    ok += 1
                    if ok == len(cnt):
                        ans += 1
        return ans

    def run(self):
        # Time Complexity: O(n²)
        # Space Complexity: O(n)

        assert self.countStaircase([5, 8, 8, 2, 2, 2]) == 9
        assert self.countStaircase([6, 6, 9, 9]) == 5
        assert self.countStaircase([2, 3, 4, 4, 3, 4]) == 8
