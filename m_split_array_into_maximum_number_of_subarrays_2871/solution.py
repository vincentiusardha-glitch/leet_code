# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2800-2899/2871.Split%20Array%20Into%20Maximum%20Number%20of%20Subarrays


class Solution:
    def maxSubarrays(self, nums: list[int]) -> int:
        score, ans = -1, 1
        for num in nums:
            score &= num
            if score == 0:
                score = -1
                ans += 1
        return 1 if ans == 1 else ans - 1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxSubarrays([1, 0, 2, 0, 1, 2]) == 3
        assert self.maxSubarrays([5, 7, 1, 3]) == 1
