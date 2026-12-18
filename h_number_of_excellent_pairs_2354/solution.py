# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2354.Number%20of%20Excellent%20Pairs
from collections import Counter


class Solution:
    def countExcellentPairs(self, nums: list[int], k: int) -> int:
        s = set(nums)
        ans = 0
        cnt = Counter()
        for v in s:
            cnt[v.bit_count()] += 1
        for v in s:
            t = v.bit_count()
            for i, x in cnt.items():
                if t + i >= k:
                    ans += x
        return ans

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.countExcellentPairs([1, 2, 3, 1], 3) == 5
        assert self.countExcellentPairs([5, 1, 1], 10) == 0
