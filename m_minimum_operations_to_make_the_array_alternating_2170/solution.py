# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2170.Minimum%20Operations%20to%20Make%20the%20Array%20Alternating
from collections import Counter
from typing import Tuple


class Solution:
    def minimumOperations(self, nums: list[int]) -> int:
        def f(i: int) -> Tuple[int, int, int, int]:
            k1 = k2 = 0
            cnt = Counter(nums[i::2])
            for k, v in cnt.items():
                if cnt[k1] < v:
                    k2, k1 = k1, k
                elif cnt[k2] < v:
                    k2 = k
            return k1, cnt[k1], k2, cnt[k2]

        a, b = f(0), f(1)
        n = len(nums)
        if a[0] != b[0]:
            return n - (a[1] + b[1])
        return n - max(a[1] + b[3], a[3] + b[1])

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minimumOperations([3, 1, 3, 2, 4, 3]) == 3
        assert self.minimumOperations([1, 2, 2, 2, 2]) == 2
