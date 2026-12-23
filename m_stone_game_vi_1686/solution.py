# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1686.Stone%20Game%20VI


class Solution:
    def stoneGameVI(self, aliceValues: list[int], bobValues: list[int]) -> int:
        vals = [(a + b, i) for i, (a, b) in enumerate(zip(aliceValues, bobValues))]
        vals.sort(reverse=True)
        a = sum(aliceValues[i] for _, i in vals[::2])
        b = sum(bobValues[i] for _, i in vals[1::2])
        if a > b:
            return 1
        if a < b:
            return -1
        return 0

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(n)

        assert self.stoneGameVI([1, 3], [2, 1]) == 1
        assert self.stoneGameVI([1, 2], [3, 1]) == 0
        assert self.stoneGameVI([2, 4, 3], [1, 6, 7]) == -1
