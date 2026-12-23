# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1705.Maximum%20Number%20of%20Eaten%20Apples
from heapq import heappop, heappush


class Solution:
    def eatenApples(self, apples: list[int], days: list[int]) -> int:
        n = len(days)
        i = ans = 0
        q = []
        while i < n or q:
            if i < n and apples[i]:
                heappush(q, (i + days[i] - 1, apples[i]))
            while q and q[0][0] < i:
                heappop(q)
            if q:
                t, v = heappop(q)
                v -= 1
                ans += 1
                if v and t > i:
                    heappush(q, (t, v))
            i += 1
        return ans

    def run(self):
        # Time Complexity: O(nlog(n)+M)
        # Space Complexity: O(n)

        assert self.eatenApples([1, 2, 3, 5, 2], [3, 2, 1, 4, 2]) == 7
        assert self.eatenApples([3, 0, 0, 0, 0, 2], [3, 0, 0, 0, 0, 2]) == 5
