# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1696.Jump%20Game%20VI
from collections import deque


class Solution:
    def maxResult(self, nums: list[int], k: int) -> int:
        n = len(nums)
        f = [0] * n
        q = deque([0])
        for i in range(n):
            if i - q[0] > k:
                q.popleft()
            f[i] = nums[i] + f[q[0]]
            while q and f[q[-1]] <= f[i]:
                q.pop()
            q.append(i)
        return f[-1]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.maxResult([1, -1, -2, 4, -7, 3], 2) == 7
        assert self.maxResult([10, -5, -2, 4, 0, 3], 3) == 17
        assert self.maxResult([1, -5, -20, 4, -1, 3, -6, -3], 2) == 0
