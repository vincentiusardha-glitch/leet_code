# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2470.Number%20of%20Subarrays%20With%20LCM%20Equal%20to%20K


from math import lcm


class Solution:
    def subarrayLCM(self, nums: list[int], k: int) -> int:
        ans = 0
        for i in range(len(nums)):
            a = 1
            for b in nums[i:]:
                if k % b:
                    break
                a = lcm(a, b)
                ans += a == k
        return ans

    def run(self):
        # Time Complexity: O(n^2*log(M))
        # Space Complexity: O(1)

        assert self.subarrayLCM([3, 6, 2, 7, 1], 6) == 4
        assert self.subarrayLCM([3], 2) == 0
