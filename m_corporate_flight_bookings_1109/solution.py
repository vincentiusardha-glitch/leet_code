# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1109.Corporate%20Flight%20Bookings
from itertools import accumulate


class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        ans = [0] * n
        for first, last, seats in bookings:
            ans[first - 1] += seats
            if last < n:
                ans[last] -= seats
        return list(accumulate(ans))

    def run(self):
        # Time Complexity: O(n+q)
        # Space Complexity: O(n)

        assert self.corpFlightBookings([[1, 2, 10], [2, 3, 20], [2, 5, 25]], 5) == [10, 55, 45, 25, 25]
        assert self.corpFlightBookings([[1, 2, 10], [2, 2, 15]], 2) == [10, 25]
