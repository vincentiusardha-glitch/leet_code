# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2134.Minimum%20Swaps%20to%20Group%20All%201%27s%20Together%20II


class Solution:
    def minSwaps(self, nums: list[int]) -> int:
        k = nums.count(1)
        mx = cnt = sum(nums[:k])
        n = len(nums)
        for i in range(k, n + k):
            cnt += nums[i % n]
            cnt -= nums[(i - k + n) % n]
            mx = max(mx, cnt)
        return k - mx

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minSwaps([0, 1, 0, 1, 1, 0, 0]) == 1
        assert self.minSwaps([0, 1, 1, 1, 0, 0, 1, 1, 0]) == 2
        assert self.minSwaps([1, 1, 0, 0, 1]) == 0
