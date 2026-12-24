# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2200-2299/2240.Number%20of%20Ways%20to%20Buy%20Pens%20and%20Pencils


class Solution:
    def waysToBuyPensPencils(self, total: int, cost1: int, cost2: int) -> int:
        ans = 0
        for x in range(total // cost1 + 1):
            y = (total - (x * cost1)) // cost2 + 1
            ans += y
        return ans

    def run(self):
        # Time Complexity: O(total/cost1)
        # Space Complexity: O(1)

        assert self.waysToBuyPensPencils(20, 10, 5) == 9
        assert self.waysToBuyPensPencils(5, 10, 10) == 1
