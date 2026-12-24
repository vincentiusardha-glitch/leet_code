# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2600-2699/2653.Sliding%20Subarray%20Beauty


class Solution:
    def getSubarrayBeauty(self, nums: list[int], k: int, x: int) -> list[int]:
        def f(x: int) -> int:
            s = 0
            for i in range(50):
                s += cnt[i]
                if s >= x:
                    return i - 50
            return 0

        cnt = [0] * 101
        for v in nums[:k]:
            cnt[v + 50] += 1
        ans = [f(x)]
        for i in range(k, len(nums)):
            cnt[nums[i] + 50] += 1
            cnt[nums[i - k] + 50] -= 1
            ans.append(f(x))
        return ans

    def run(self):
        # Time Complexity: O(50n)
        # Space Complexity: O(100)

        assert self.getSubarrayBeauty([1, -1, -3, -2, 3], 3, 2) == [-1, -2, -2]
        assert self.getSubarrayBeauty([-1, -2, -3, -4, -5], 2, 2) == [-1, -2, -3, -4]
        assert self.getSubarrayBeauty([-3, 1, 2, -3, 0, -3], 2, 1) == [-3, 0, -3, -3, -3]
