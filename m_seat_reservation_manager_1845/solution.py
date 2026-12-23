# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1800-1899/1845.Seat%20Reservation%20Manager
from heapq import heappop, heappush


class SeatManager:
    def __init__(self, n: int):
        self.q = list(range(1, n + 1))

    def reserve(self) -> int:
        return heappop(self.q)

    def unreserve(self, seatNumber: int) -> None:
        heappush(self.q, seatNumber)


class Solution:

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(n)

        obj = SeatManager(5)
        assert obj.reserve() == 1
        assert obj.reserve() == 2
        obj.unreserve(2)
        assert obj.reserve() == 2
        assert obj.reserve() == 3
        assert obj.reserve() == 4
        assert obj.reserve() == 5
        obj.unreserve(5)
