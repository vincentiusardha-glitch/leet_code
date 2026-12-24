# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2597.The%20Number%20of%20Beautiful%20Subsets
from collections import Counter


class Solution:
    def beautifulSubsets(self, nums: list[int], k: int) -> int:
        def dfs(i: int) -> None:
            nonlocal ans
            if i >= len(nums):
                ans += 1
                return
            dfs(i + 1)
            if cnt[nums[i] + k] == 0 and cnt[nums[i] - k] == 0:
                cnt[nums[i]] += 1
                dfs(i + 1)
                cnt[nums[i]] -= 1

        ans = -1
        cnt = Counter()
        dfs(0)
        return ans

    def run(self):
        # Time Complexity: O(2^n)
        # Space Complexity: O(n)

        assert self.beautifulSubsets([2, 4, 6], 2) == 4
        assert self.beautifulSubsets([1], 1) == 1
