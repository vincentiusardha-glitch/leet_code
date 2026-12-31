# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4062.Transform%20Array%20Using%20Pair%20Operations


class Solution:
    def canTransform(self, source: list[int], target: list[int]) -> bool:
        return sum(source) == sum(target)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.canTransform([1, 2, 3], [0, 2, 4]) == True
        assert self.canTransform([-5, -5], [-15, 5]) == True
        assert self.canTransform([1, 2, 1], [0, 2, 5]) == False
