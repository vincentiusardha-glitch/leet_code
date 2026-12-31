# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3000-3099/3048.Earliest%20Second%20to%20Mark%20Indices%20I
from bisect import bisect_left


class Solution:
    def earliestSecondToMarkIndices(
        self, nums: list[int], changeIndices: list[int]
    ) -> int:
        def check(t: int) -> bool:
            decrement = 0
            marked = 0
            last = {i: s for s, i in enumerate(changeIndices[:t])}
            for s, i in enumerate(changeIndices[:t]):
                if last[i] == s:
                    if decrement < nums[i - 1]:
                        return False
                    decrement -= nums[i - 1]
                    marked += 1
                else:
                    decrement += 1
            return marked == len(nums)

        m = len(changeIndices)
        l = bisect_left(range(1, m + 2), True, key=check) + 1
        return -1 if l > m else l

    def run(self):
        # Time Complexity: O(mlog(m))
        # Space Complexity: O(n)

        assert self.earliestSecondToMarkIndices([2, 2, 0], [2, 2, 2, 2, 3, 2, 2, 1]) == 8
        assert self.earliestSecondToMarkIndices([1, 3], [1, 1, 1, 2, 1, 1, 1]) == 6
        assert self.earliestSecondToMarkIndices([0, 1], [2, 2, 2]) == -1
