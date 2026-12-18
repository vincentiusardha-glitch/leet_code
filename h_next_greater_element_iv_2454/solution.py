# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2454.Next%20Greater%20Element%20IV
from sortedcontainers import SortedList


class Solution:
    def secondGreaterElement(self, nums: list[int]) -> list[int]:
        arr = [(x, i) for i, x in enumerate(nums)]
        arr.sort(key=lambda x: -x[0])
        sl = SortedList()
        n = len(nums)
        ans = [-1] * n
        for _, i in arr:
            j = sl.bisect_right(i)
            if j + 1 < len(sl):
                ans[i] = nums[sl[j + 1]]
            sl.add(i)
        return ans

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.secondGreaterElement([2, 4, 0, 9, 6]) == [9, 6, 6, -1, -1]
        assert self.secondGreaterElement([3, 3]) == [-1, -1]
