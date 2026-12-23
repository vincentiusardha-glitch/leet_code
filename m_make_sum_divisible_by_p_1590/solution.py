# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1590.Make%20Sum%20Divisible%20by%20P


class Solution:
    def minSubarray(self, nums: list[int], p: int) -> int:
        k = sum(nums) % p
        if k == 0:
            return 0
        last = {0: -1}
        cur = 0
        ans = len(nums)
        for i, x in enumerate(nums):
            cur = (cur + x) % p
            target = (cur - k + p) % p
            if target in last:
                ans = min(ans, i - last[target])
            last[cur] = i
        return -1 if ans == len(nums) else ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minSubarray([3, 1, 4, 2], 6) == 1
        assert self.minSubarray([6, 3, 5, 2], 9) == 2
        assert self.minSubarray([1, 2, 3], 3) == 0
