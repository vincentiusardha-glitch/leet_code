# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1654.Minimum%20Jumps%20to%20Reach%20Home
from collections import deque


class Solution:
    def minimumJumps(self, forbidden: list[int], a: int, b: int, x: int) -> int:
        s = set(forbidden)
        q = deque([(0, 1)])
        vis = {(0, 1)}
        ans = 0
        while q:
            for _ in range(len(q)):
                i, k = q.popleft()
                if i == x:
                    return ans
                nxt = [(i + a, 1)]
                if k & 1:
                    nxt.append((i - b, 0))
                for j, k in nxt:
                    if 0 <= j < 6000 and j not in s and (j, k) not in vis:
                        q.append((j, k))
                        vis.add((j, k))
            ans += 1
        return -1

    def run(self):
        # Time Complexity: O(M)
        # Space Complexity: O(M)

        assert self.minimumJumps([14, 4, 18, 1, 15], 3, 15, 9) == 3
        assert self.minimumJumps([8, 3, 16, 6, 12, 20], 15, 13, 11) == -1
        assert self.minimumJumps([1, 6, 2, 14, 5, 17, 4], 16, 9, 7) == 2
