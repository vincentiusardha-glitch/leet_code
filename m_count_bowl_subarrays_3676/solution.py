# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3676.Count%20Bowl%20Subarrays


class Solution:
    def bowlSubarrays(self, nums: list[int]) -> int:
        stack = []
        ans = 0
        for i, x in enumerate(nums):
            while stack and nums[stack[-1]] < x:
                ans += i - stack.pop() > 1
            if stack:
                ans += i - stack[-1] > 1
            stack.append(i)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.bowlSubarrays([2, 5, 3, 1, 4]) == 2
        assert self.bowlSubarrays([5, 1, 2, 3, 4]) == 3
        assert self.bowlSubarrays([1000000000, 999999999, 999999998]) == 0
