# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1345.Jump%20Game%20IV
from collections import defaultdict, deque


class Solution:
    def minJumps(self, arr: list[int]) -> int:
        g = defaultdict(list)
        for i, x in enumerate(arr):
            g[x].append(i)
        q = deque([0])
        vis = {0}
        ans = 0
        while 1:
            for _ in range(len(q)):
                i = q.popleft()
                if i == len(arr) - 1:
                    return ans
                for j in (i + 1, i - 1, *g.pop(arr[i], [])):
                    if 0 <= j < len(arr) and j not in vis:
                        q.append(j)
                        vis.add(j)
            ans += 1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.minJumps([100, -23, -23, 404, 100, 23, 23, 23, 3, 404]) == 3
        assert self.minJumps([7]) == 0
        assert self.minJumps([7, 6, 9, 6, 9, 6, 9, 7]) == 1
