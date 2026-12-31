# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4034.Minimum%20Bishop%20Moves%20to%20Reach%20Target


class Solution:
    def minBishopMoves(self, source: list[int], target: list[int]) -> int:
        sr, sc = source
        tr, tc = target
        if (sr + sc) % 2 != (tr + tc) % 2:
            return -1
        if abs(sr - tr) == abs(sc - tc):
            return 1
        return 2

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(1)

        assert self.minBishopMoves([8, 1], [1, 8]) == 1
        assert self.minBishopMoves([4, 2], [1, 3]) == 2
        assert self.minBishopMoves([1, 1], [3, 4]) == -1
