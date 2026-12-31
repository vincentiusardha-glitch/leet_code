# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/4000-4099/4080.Design%20Bus%20Seat%20Booking%20System


class BusBooking:
    def __init__(self, n: int):
        self.tot = 0
        self.min_tot = 0
        self.cost_data = [[0] * 4 for _ in range(n)]

    def toggle(self, seat: str) -> None:
        i = int(seat[1:]) - 1
        j = ord(seat[0]) - ord("A")
        if self.cost_data[i][j] > 0:
            self.min_tot -= 1
            self.tot -= self.cost_data[i][j]
            self.cost_data[i][j] = 0
            return
        cost = 1
        if (j == 0 and self.cost_data[i][1] > 0) or (
            j == 3 and self.cost_data[i][2] > 0
        ):
            cost = 3
        self.min_tot += 1
        self.tot += cost
        self.cost_data[i][j] = cost

    def getTotalTime(self) -> int:
        return self.tot

    def getMinTime(self) -> int:
        return self.min_tot


class Solution:

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        obj = BusBooking(20)
        obj.toggle('B3')
        obj.toggle('A3')
        assert obj.getTotalTime() == 4
        assert obj.getMinTime() == 2
        obj.toggle('C3')
        obj.toggle('D3')
        assert obj.getTotalTime() == 8
        assert obj.getMinTime() == 4
