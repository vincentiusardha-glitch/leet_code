# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2364.Count%20Number%20of%20Bad%20Pairs
from collections import Counter


class Solution:
    def countBadPairs(self, nums: list[int]) -> int:
        cnt = Counter()
        ans = 0
        for i, x in enumerate(nums):
            ans += i - cnt[i - x]
            cnt[i - x] += 1
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.countBadPairs([4, 1, 3, 3]) == 5
        assert self.countBadPairs([1, 2, 3, 4, 5]) == 0
