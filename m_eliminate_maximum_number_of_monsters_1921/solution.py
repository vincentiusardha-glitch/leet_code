# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1921.Eliminate%20Maximum%20Number%20of%20Monsters


class Solution:
    def eliminateMaximum(self, dist: list[int], speed: list[int]) -> int:
        times = sorted((d - 1) // s for d, s in zip(dist, speed))
        for i, t in enumerate(times):
            if t < i:
                return i
        return len(times)

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.eliminateMaximum([1, 3, 4], [1, 1, 1]) == 3
        assert self.eliminateMaximum([1, 1, 2, 3], [1, 1, 1, 1]) == 1
        assert self.eliminateMaximum([3, 2, 4], [5, 3, 2]) == 1
