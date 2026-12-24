# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2799.Count%20Complete%20Subarrays%20in%20an%20Array


class Solution:
    def countCompleteSubarrays(self, nums: list[int]) -> int:
        cnt = len(set(nums))
        ans, n = 0, len(nums)
        for i in range(n):
            s = set()
            for x in nums[i:]:
                s.add(x)
                if len(s) == cnt:
                    ans += 1
        return ans

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.countCompleteSubarrays([1, 3, 1, 2, 2]) == 4
        assert self.countCompleteSubarrays([5, 5, 5, 5]) == 10
