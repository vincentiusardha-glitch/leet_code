# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3000-3099/3096.Minimum%20Levels%20to%20Gain%20More%20Points


class Solution:
    def minimumLevels(self, possible: list[int]) -> int:
        s = sum(-1 if x == 0 else 1 for x in possible)
        t = 0
        for i, x in enumerate(possible[:-1], 1):
            t += -1 if x == 0 else 1
            if t > s - t:
                return i
        return -1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minimumLevels([1, 0, 1, 0]) == 1
        assert self.minimumLevels([1, 1, 1, 1, 1]) == 3
        assert self.minimumLevels([0, 0]) == -1
