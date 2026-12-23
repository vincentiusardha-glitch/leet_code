# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1833.Maximum%20Ice%20Cream%20Bars


class Solution:
    def maxIceCream(self, costs: list[int], coins: int) -> int:
        costs.sort()
        for i, c in enumerate(costs):
            if coins < c:
                return i
            coins -= c
        return len(costs)

    def run(self):
        # Time Complexity: O(nlog(n))
        # Space Complexity: O(log(n))

        assert self.maxIceCream([1, 3, 2, 4, 1], 7) == 4
        assert self.maxIceCream([10, 6, 8, 7, 7, 8], 5) == 0
        assert self.maxIceCream([1, 6, 3, 1, 2, 5], 20) == 6
