# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3829.Design%20Ride%20Sharing%20System


from collections import OrderedDict


class RideSharingSystem:
    def __init__(self):
        self.riders = OrderedDict()
        self.drivers = OrderedDict()

    def addRider(self, riderId: int) -> None:
        self.riders[riderId] = None

    def addDriver(self, driverId: int) -> None:
        self.drivers[driverId] = None

    def matchDriverWithRider(self) -> list[int]:
        if not self.riders or not self.drivers:
            return [-1, -1]
        return [self.drivers.popitem(last=False)[0], self.riders.popitem(last=False)[0]]

    def cancelRider(self, riderId: int) -> None:
        self.riders.pop(riderId, None)


class Solution:

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(n)

        obj = RideSharingSystem()
        obj.addRider(3)
        obj.addDriver(2)
        obj.addRider(1)
        assert obj.matchDriverWithRider() == [2, 3]
        obj.addDriver(5)
        obj.cancelRider(3)
        assert obj.matchDriverWithRider() == [5, 1]
        assert obj.matchDriverWithRider() == [-1, -1]
