# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2419.Longest%20Subarray%20With%20Maximum%20Bitwise%20AND


class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        mx = max(nums)
        ans = cnt = 0
        for x in nums:
            if x == mx:
                cnt += 1
                ans = max(ans, cnt)
            else:
                cnt = 0
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.longestSubarray([1, 2, 3, 3, 2, 2]) == 2
        assert self.longestSubarray([1, 2, 3, 4]) == 1
