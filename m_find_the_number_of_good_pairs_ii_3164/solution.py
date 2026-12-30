# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3164.Find%20the%20Number%20of%20Good%20Pairs%20II
from collections import Counter


class Solution:
    def numberOfPairs(self, nums1: list[int], nums2: list[int], k: int) -> int:
        cnt1 = Counter(x // k for x in nums1 if x % k == 0)
        if not cnt1:
            return 0
        cnt2 = Counter(nums2)
        ans = 0
        mx = max(cnt1)
        for x, v in cnt2.items():
            s = sum(cnt1[y] for y in range(x, mx + 1, x))
            ans += s * v
        return ans

    def run(self):
        # Time Complexity: O(n+m+(M/k)log(m))
        # Space Complexity: O(n+m)

        assert self.numberOfPairs([1, 3, 4], [1, 3, 4], 1) == 5
        assert self.numberOfPairs([1, 2, 4, 12], [2, 4], 3) == 2
