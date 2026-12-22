# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0822.Card%20Flipping%20Game
from itertools import chain


class Solution:
    def flipgame(self, fronts: list[int], backs: list[int]) -> int:
        s = {a for a, b in zip(fronts, backs) if a == b}
        return min((x for x in chain(fronts, backs) if x not in s), default=0)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.flipgame([1, 2, 4, 4, 7], [1, 3, 4, 1, 3]) == 2
        assert self.flipgame([1], [1]) == 0
