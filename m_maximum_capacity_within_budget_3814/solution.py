# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3814.Maximum%20Capacity%20Within%20Budget
from sortedcontainers import SortedList


class Solution:
    def maxCapacity(self, costs: list[int], capacity: list[int], budget: int) -> int:
        arr = []
        for a, b in zip(costs, capacity):
            if a < budget:
                arr.append((a, b))
        if not arr:
            return 0
        arr.sort()
        remain = SortedList()
        for i, (_, b) in enumerate(arr):
            remain.add((b, i))
        i, j = 0, len(arr) - 1
        ans = remain[-1][0]
        while i < j:
            remain.discard((arr[i][1], i))
            while i < j and arr[i][0] + arr[j][0] >= budget:
                remain.discard((arr[j][1], j))
                j -= 1
            if remain:
                ans = max(ans, arr[i][1] + remain[-1][0])
            i += 1
        return ans

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.maxCapacity([4, 8, 5, 3], [1, 5, 2, 7], 8) == 8
        assert self.maxCapacity([3, 5, 7, 4], [2, 4, 3, 6], 7) == 6
        assert self.maxCapacity([2, 2, 2], [3, 5, 4], 5) == 9
