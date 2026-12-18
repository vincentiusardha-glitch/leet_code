# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2500-2599/2534.Time%20Taken%20to%20Cross%20the%20Door
from collections import deque


class Solution:
    def timeTaken(self, arrival: list[int], state: list[int]) -> list[int]:
        q = [deque(), deque()]
        n = len(arrival)
        t = i = 0
        st = 1
        ans = [0] * n
        while i < n or q[0] or q[1]:
            while i < n and arrival[i] <= t:
                q[state[i]].append(i)
                i += 1
            if q[0] and q[1]:
                ans[q[st].popleft()] = t
            elif q[0] or q[1]:
                st = 0 if q[0] else 1
                ans[q[st].popleft()] = t
            else:
                st = 1
            t += 1
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.timeTaken([0, 1, 1, 2, 4], [0, 1, 0, 0, 1]) == [0, 3, 1, 2, 4]
        assert self.timeTaken([0, 0, 0], [1, 0, 1]) == [0, 2, 1]
