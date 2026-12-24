# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2348.Number%20of%20Zero-Filled%20Subarrays


class Solution:
    def zeroFilledSubarray(self, nums: list[int]) -> int:
        ans = cnt = 0
        for x in nums:
            if x == 0:
                cnt += 1
                ans += cnt
            else:
                cnt = 0
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.zeroFilledSubarray([1, 3, 0, 0, 2, 0, 0, 4]) == 6
        assert self.zeroFilledSubarray([0, 0, 0, 2, 0, 0]) == 9
        assert self.zeroFilledSubarray([2, 10, 2019]) == 0
