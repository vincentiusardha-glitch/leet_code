# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4011.Count%20Subarrays%20With%20Even%20Odd%20Ratio%20I


class Solution:
    def countRatioSubarrays(self, nums: list[int], a: int, b: int) -> int:
        ans = 0
        n = len(nums)
        for i in range(n):
            y = 0
            for j in range(i, n):
                y += nums[j] % 2
                x = j - i + 1 - y
                if y and (x / y) <= (a / b):
                    ans += 1
        return ans

    def run(self):
        # Time Complexity: O(n²)
        # Space Complexity: O(n)

        assert self.countRatioSubarrays([1, 2, 1, 2], 3, 2) == 7
        assert self.countRatioSubarrays([2, 2, 1], 2, 1) == 3
        assert self.countRatioSubarrays([2, 2, 2], 1, 1) == 0
