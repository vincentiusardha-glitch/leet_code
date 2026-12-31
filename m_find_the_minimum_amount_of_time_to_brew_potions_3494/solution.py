# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3400-3499/3494.Find%20the%20Minimum%20Amount%20of%20Time%20to%20Brew%20Potions


class Solution:
    def minTime(self, skill: list[int], mana: list[int]) -> int:
        max = lambda a, b: a if a > b else b
        n = len(skill)
        f = [0] * n
        for x in mana:
            tot = 0
            for i in range(n):
                tot = max(tot, f[i]) + skill[i] * x
            f[-1] = tot
            for i in range(n - 2, -1, -1):
                f[i] = f[i + 1] - skill[i + 1] * x
        return f[-1]

    def run(self):
        # Time Complexity: O(nm)
        # Space Complexity: O(n)

        assert self.minTime([1, 5, 2, 4], [5, 1, 4, 2]) == 110
        assert self.minTime([1, 1, 1], [1, 1, 1]) == 5
        assert self.minTime([1, 2, 3, 4], [1, 2]) == 21
