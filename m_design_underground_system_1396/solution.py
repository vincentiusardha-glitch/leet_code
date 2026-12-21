# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1396.Design%20Underground%20System


class UndergroundSystem:
    def __init__(self):
        self.ts = {}
        self.d = {}

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.ts[id] = (t, stationName)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        t0, station = self.ts[id]
        x = self.d.get((station, stationName), (0, 0))
        self.d[(station, stationName)] = (x[0] + t - t0, x[1] + 1)

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        x = self.d[(startStation, endStation)]
        return x[0] / x[1]


class Solution:

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(n)

        obj = UndergroundSystem()
        obj.checkIn(45, 'Leyton', 3)
        obj.checkIn(32, 'Paradise', 8)
        obj.checkIn(27, 'Leyton', 10)
        obj.checkOut(45, 'Waterloo', 15)
        obj.checkOut(27, 'Waterloo', 20)
        obj.checkOut(32, 'Cambridge', 22)
        assert obj.getAverageTime('Paradise', 'Cambridge') == 14.0
        assert obj.getAverageTime('Leyton', 'Waterloo') == 11.0
        obj.checkIn(10, 'Leyton', 24)
        assert obj.getAverageTime('Leyton', 'Waterloo') == 11.0
        obj.checkOut(10, 'Waterloo', 38)
        assert obj.getAverageTime('Leyton', 'Waterloo') == 12.0
