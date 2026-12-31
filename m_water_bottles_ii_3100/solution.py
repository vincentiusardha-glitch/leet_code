# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3100-3199/3100.Water%20Bottles%20II


class Solution:
    def maxBottlesDrunk(self, numBottles: int, numExchange: int) -> int:
        ans = numBottles
        while numBottles >= numExchange:
            numBottles -= numExchange
            numExchange += 1
            ans += 1
            numBottles += 1
        return ans

    def run(self):
        # Time Complexity: O(sqrt{n})
        # Space Complexity: O(1)

        assert self.maxBottlesDrunk(13, 6) == 15
        assert self.maxBottlesDrunk(10, 3) == 13
