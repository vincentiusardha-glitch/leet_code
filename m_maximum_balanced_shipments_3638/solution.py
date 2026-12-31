# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3600-3699/3638.Maximum%20Balanced%20Shipments


class Solution:
    def maxBalancedShipments(self, weight: list[int]) -> int:
        ans = mx = 0
        for x in weight:
            mx = max(mx, x)
            if x < mx:
                ans += 1
                mx = 0
        return ans

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxBalancedShipments([2, 5, 1, 4, 3]) == 2
        assert self.maxBalancedShipments([4, 4]) == 0
