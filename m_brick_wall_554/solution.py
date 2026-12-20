# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0500-0599/0554.Brick%20Wall
from collections import Counter


class Solution:
    def leastBricks(self, wall: list[list[int]]) -> int:
        cnt = Counter()
        for row in wall:
            s = 0
            for x in row[:-1]:
                s += x
                cnt[s] += 1
        return len(wall) - max(cnt.values(), default=0)

    def run(self):
        # Time Complexity: O(bricks)
        # Space Complexity: O(bricks)

        assert self.leastBricks([[1, 2, 2, 1], [3, 1, 2], [1, 3, 2], [2, 4], [3, 1, 2], [1, 3, 1, 1]]) == 2
        assert self.leastBricks([[1], [1], [1]]) == 3
