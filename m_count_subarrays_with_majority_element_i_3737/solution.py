# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3737.Count%20Subarrays%20With%20Majority%20Element%20I


class Solution:
    def countMajoritySubarrays(self, nums: list[int], target: int) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            cnt = 0
            for j in range(i, n):
                cnt += int(nums[j] == target)
                if cnt * 2 > j - i + 1:
                    ans += 1
        return ans

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(1)

        assert self.countMajoritySubarrays([1, 2, 2, 3], 2) == 5
        assert self.countMajoritySubarrays([1, 1, 1, 1], 1) == 10
        assert self.countMajoritySubarrays([1, 2, 3], 4) == 0
