# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1606.Find%20Servers%20That%20Handled%20Most%20Number%20of%20Requests
from sortedcontainers import SortedList
from heapq import heappop, heappush


class Solution:
    def busiestServers(self, k: int, arrival: list[int], load: list[int]) -> list[int]:
        free = SortedList(range(k))
        busy = []
        cnt = [0] * k
        for i, (start, t) in enumerate(zip(arrival, load)):
            while busy and busy[0][0] <= start:
                free.add(busy[0][1])
                heappop(busy)
            if not free:
                continue
            j = free.bisect_left(i % k)
            if j == len(free):
                j = 0
            server = free[j]
            cnt[server] += 1
            heappush(busy, (start + t, server))
            free.remove(server)

        mx = max(cnt)
        return [i for i, v in enumerate(cnt) if v == mx]

    def run(self):
        # Time Complexity: O(n log n)
        # Space Complexity: O(n)

        assert self.busiestServers(3, [1, 2, 3, 4, 5], [5, 2, 3, 3, 3]) == [1]
        assert self.busiestServers(3, [1, 2, 3, 4], [1, 2, 1, 2]) == [0]
        assert self.busiestServers(3, [1, 2, 3], [10, 12, 11]) == [0, 1, 2]
