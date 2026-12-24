# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2780.Minimum%20Index%20of%20a%20Valid%20Split
from collections import Counter


class Solution:
    def minimumIndex(self, nums: list[int]) -> int:
        x, cnt = Counter(nums).most_common(1)[0]
        cur = 0
        for i, v in enumerate(nums, 1):
            if v == x:
                cur += 1
                if cur * 2 > i and (cnt - cur) * 2 > len(nums) - i:
                    return i - 1
        return -1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minimumIndex([1, 2, 2, 2]) == 2
        assert self.minimumIndex([2, 1, 3, 1, 1, 1, 7, 1, 2, 1]) == 4
        assert self.minimumIndex([3, 3, 3, 3, 7, 2, 2]) == -1
