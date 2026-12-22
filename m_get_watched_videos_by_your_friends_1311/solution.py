# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1311.Get%20Watched%20Videos%20by%20Your%20Friends
from collections import Counter, deque


class Solution:
    def watchedVideosByFriends(
        self,
        watchedVideos: list[list[str]],
        friends: list[list[int]],
        id: int,
        level: int,
    ) -> list[str]:
        q = deque([id])
        vis = {id}
        for _ in range(level):
            for _ in range(len(q)):
                i = q.popleft()
                for j in friends[i]:
                    if j not in vis:
                        vis.add(j)
                        q.append(j)
        cnt = Counter()
        for i in q:
            for v in watchedVideos[i]:
                cnt[v] += 1
        return sorted(cnt.keys(), key=lambda k: (cnt[k], k))

    def run(self):
        # Time Complexity: O(V+E+L*log(L+1))
        # Space Complexity: O(V+L)

        assert self.watchedVideosByFriends([['A', 'B'], ['C'], ['B', 'C'], ['D']], [[1, 2], [0, 3], [0, 3], [1, 2]], 0, 1) == ['B', 'C']
        assert self.watchedVideosByFriends([['A', 'B'], ['C'], ['B', 'C'], ['D']], [[1, 2], [0, 3], [0, 3], [1, 2]], 0, 2) == ['D']
