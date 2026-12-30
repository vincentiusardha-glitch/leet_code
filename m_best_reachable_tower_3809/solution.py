# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3809.Best%20Reachable%20Tower


class Solution:
    def bestTower(
        self, towers: list[list[int]], center: list[int], radius: int
    ) -> list[int]:
        cx, cy = center
        idx = -1
        for i, (x, y, q) in enumerate(towers):
            dist = abs(x - cx) + abs(y - cy)
            if dist > radius:
                continue
            if (
                idx == -1
                or towers[idx][2] < q
                or (towers[idx][2] == q and towers[i][:2] < towers[idx][:2])
            ):
                idx = i
        return [-1, -1] if idx == -1 else towers[idx][:2]

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.bestTower([[1, 2, 5], [2, 1, 7], [3, 1, 9]], [1, 1], 2) == [3, 1]
        assert self.bestTower([[1, 3, 4], [2, 2, 4], [4, 4, 7]], [0, 0], 5) == [1, 3]
        assert self.bestTower([[5, 6, 8], [0, 3, 5]], [1, 2], 1) == [-1, -1]
