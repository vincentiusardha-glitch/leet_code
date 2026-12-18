# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1847.Closest%20Room
from sortedcontainers import SortedList


class Solution:
    def closestRoom(
        self, rooms: list[list[int]], queries: list[list[int]]
    ) -> list[int]:
        rooms.sort(key=lambda x: x[1])
        k = len(queries)
        idx = sorted(range(k), key=lambda i: queries[i][1])
        ans = [-1] * k
        i, n = 0, len(rooms)
        sl = SortedList(x[0] for x in rooms)
        for j in idx:
            prefer, minSize = queries[j]
            while i < n and rooms[i][1] < minSize:
                sl.remove(rooms[i][0])
                i += 1
            if i == n:
                break
            p = sl.bisect_left(prefer)
            if p < len(sl):
                ans[j] = sl[p]
            if p and (ans[j] == -1 or ans[j] - prefer >= prefer - sl[p - 1]):
                ans[j] = sl[p - 1]
        return ans

    def run(self):
        # Time Complexity: O((n+q)* log (n+q))
        # Space Complexity: O(n+q)

        assert self.closestRoom([[2, 2], [1, 2], [3, 2]], [[3, 1], [3, 3], [5, 2]]) == [
            3,
            -1,
            3,
        ]
        assert self.closestRoom(
            [[1, 4], [2, 3], [3, 5], [4, 1], [5, 2]], [[2, 3], [2, 4], [2, 5]]
        ) == [2, 1, 3]
