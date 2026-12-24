# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2700-2799/2766.Relocate%20Marbles


class Solution:
    def relocateMarbles(
        self, nums: list[int], moveFrom: list[int], moveTo: list[int]
    ) -> list[int]:
        pos = set(nums)
        for f, t in zip(moveFrom, moveTo):
            pos.remove(f)
            pos.add(t)
        return sorted(pos)

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.relocateMarbles([1, 6, 7, 8], [1, 7, 2], [2, 9, 5]) == [5, 6, 8, 9]
        assert self.relocateMarbles([1, 1, 3, 3], [1, 3], [2, 2]) == [2]
