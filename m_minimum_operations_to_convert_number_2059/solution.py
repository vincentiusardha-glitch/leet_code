# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2059.Minimum%20Operations%20to%20Convert%20Number
from collections import deque


class Solution:
    def minimumOperations(self, nums: list[int], start: int, goal: int) -> int:
        op1 = lambda x, y: x + y
        op2 = lambda x, y: x - y
        op3 = lambda x, y: x ^ y
        ops = [op1, op2, op3]
        vis = [False] * 1001
        q = deque([(start, 0)])
        while q:
            x, step = q.popleft()
            for num in nums:
                for op in ops:
                    nx = op(x, num)
                    if nx == goal:
                        return step + 1
                    if 0 <= nx <= 1000 and not vis[nx]:
                        q.append((nx, step + 1))
                        vis[nx] = True
        return -1

    def run(self):
        # Time Complexity: O(1001*n)
        # Space Complexity: O(1001)

        assert self.minimumOperations([2, 4, 12], 2, 12) == 2
        assert self.minimumOperations([3, 5, 7], 0, -4) == 2
        assert self.minimumOperations([2, 8, 16], 0, 1) == -1
