# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3969.Valid%20Subarrays%20With%20Matching%20Sum%20Digits%20I


class Solution:
    def countValidSubarrays(self, nums: list[int], x: int) -> int:
        n = len(nums)
        ans = 0
        for l in range(n):
            s = 0
            for r in range(l, n):
                s += nums[r]
                if s % 10 == x and int(str(s)[0]) == x:
                    ans += 1
        return ans

    def run(self):
        # Time Complexity: O(n²)
        # Space Complexity: O(n)

        assert self.countValidSubarrays([1, 100, 1], 1) == 4
        assert self.countValidSubarrays([1], 2) == 0
