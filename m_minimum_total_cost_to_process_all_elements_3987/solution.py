# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3987.Minimum%20Total%20Cost%20to%20Process%20All%20Elements


class Solution:
    def minimumCost(self, nums: list[int], k: int) -> int:
        cnt = 0
        cur = k
        mod = 10**9 + 7
        for x in nums:
            diff = x - cur
            if diff > 0:
                m = (diff + k - 1) // k
                cur += m * k
                cnt += m
            cur -= x
        cnt %= mod
        return (1 + cnt) * cnt // 2 % mod

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minimumCost([1, 2, 3, 4], 4) == 3
        assert self.minimumCost([1, 1, 7, 14], 4) == 15
        assert self.minimumCost([1, 2, 3, 4], 10) == 0
