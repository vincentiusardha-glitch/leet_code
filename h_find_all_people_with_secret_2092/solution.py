# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2092.Find%20All%20People%20With%20Secret
from collections import defaultdict, deque


class Solution:
    def findAllPeople(
        self, n: int, meetings: list[list[int]], firstPerson: int
    ) -> list[int]:
        vis = [False] * n
        vis[0] = vis[firstPerson] = True
        meetings.sort(key=lambda x: x[2])
        i, m = 0, len(meetings)
        while i < m:
            j = i
            while j + 1 < m and meetings[j + 1][2] == meetings[i][2]:
                j += 1
            s = set()
            g = defaultdict(list)
            for x, y, _ in meetings[i : j + 1]:
                g[x].append(y)
                g[y].append(x)
                s.update([x, y])
            q = deque([u for u in s if vis[u]])
            while q:
                u = q.popleft()
                for v in g[u]:
                    if not vis[v]:
                        vis[v] = True
                        q.append(v)
            i = j + 1
        return [i for i, v in enumerate(vis) if v]

    def run(self):
        # Time Complexity: O(m log m)
        # Space Complexity: O(m+n)

        assert self.findAllPeople(6, [[1, 2, 5], [2, 3, 8], [1, 5, 10]], 1) == [
            0,
            1,
            2,
            3,
            5,
        ]
        assert self.findAllPeople(4, [[3, 1, 3], [1, 2, 2], [0, 3, 3]], 3) == [0, 1, 3]
        assert self.findAllPeople(5, [[3, 4, 2], [1, 2, 1], [2, 3, 1]], 1) == [
            0,
            1,
            2,
            3,
            4,
        ]
