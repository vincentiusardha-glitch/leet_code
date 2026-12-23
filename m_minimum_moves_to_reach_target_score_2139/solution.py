# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2139.Minimum%20Moves%20to%20Reach%20Target%20Score


class Solution:
    def minMoves(self, target: int, maxDoubles: int) -> int:
        if target == 1:
            return 0
        if maxDoubles == 0:
            return target - 1
        if target % 2 == 0 and maxDoubles:
            return 1 + self.minMoves(target >> 1, maxDoubles - 1)
        return 1 + self.minMoves(target - 1, maxDoubles)

    def run(self):
        # Time Complexity: O(min(logtarget,maxDoubles))
        # Space Complexity: O(min(logtarget,maxDoubles))

        assert self.minMoves(5, 0) == 4
        assert self.minMoves(19, 2) == 7
        assert self.minMoves(10, 4) == 4
