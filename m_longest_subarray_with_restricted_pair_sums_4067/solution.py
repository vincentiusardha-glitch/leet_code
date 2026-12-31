# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4067.Longest%20Subarray%20With%20Restricted%20Pair%20Sums


class Solution:
    def maxSubarray(self, nums: list[int]) -> int:
        mx = max(nums)
        cnt_s = [0] * (mx << 1 | 1)
        cnt_d = [0] * (mx + 1)
        ans = l = 0

        for r, x in enumerate(nums):
            while cnt_s[x] > 0 or cnt_d[x] > 0:
                y = nums[l]
                l += 1
                for z in nums[l:r]:
                    cnt_s[y + z] -= 1
                    cnt_d[abs(y - z)] -= 1

            for y in nums[l:r]:
                cnt_s[x + y] += 1
                cnt_d[abs(x - y)] += 1

            ans = max(ans, r - l + 1)
        return ans

    def run(self):
        # Time Complexity: O(n+M)
        # Space Complexity: O(M)

        assert self.maxSubarray([2, 3, 5, 3, 2, 1]) == 3
        assert self.maxSubarray([3, 4, 5, 6]) == 4
