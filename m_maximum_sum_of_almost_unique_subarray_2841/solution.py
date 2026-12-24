# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2800-2899/2841.Maximum%20Sum%20of%20Almost%20Unique%20Subarray
from collections import Counter


class Solution:
    def maxSum(self, nums: list[int], m: int, k: int) -> int:
        cnt = Counter(nums[:k])
        s = sum(nums[:k])
        ans = s if len(cnt) >= m else 0
        for i in range(k, len(nums)):
            cnt[nums[i]] += 1
            cnt[nums[i - k]] -= 1
            s += nums[i] - nums[i - k]
            if cnt[nums[i - k]] == 0:
                cnt.pop(nums[i - k])
            if len(cnt) >= m:
                ans = max(ans, s)
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(k)

        assert self.maxSum([2, 6, 7, 3, 1, 7], 3, 4) == 18
        assert self.maxSum([5, 9, 9, 2, 4, 5, 4], 1, 3) == 23
        assert self.maxSum([1, 2, 1, 2, 1, 2, 1], 3, 3) == 0
