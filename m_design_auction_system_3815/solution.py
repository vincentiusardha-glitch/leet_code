# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3815.Design%20Auction%20System
from collections import defaultdict
from sortedcontainers import SortedList


class AuctionSystem:

    def __init__(self):
        self.items = defaultdict(SortedList)
        self.users = {}

    def addBid(self, userId: int, itemId: int, bidAmount: int) -> None:
        if userId not in self.users:
            self.users[userId] = {}
        if itemId in self.users[userId]:
            self.removeBid(userId, itemId)
        self.users[userId][itemId] = bidAmount
        self.items[itemId].add((bidAmount, userId))

    def updateBid(self, userId: int, itemId: int, newAmount: int) -> None:
        oldAmount = self.users[userId][itemId]
        self.items[itemId].remove((oldAmount, userId))
        self.items[itemId].add((newAmount, userId))
        self.users[userId][itemId] = newAmount

    def removeBid(self, userId: int, itemId: int) -> None:
        oldAmount = self.users[userId][itemId]
        self.items[itemId].remove((oldAmount, userId))
        self.users[userId].pop(itemId)

    def getHighestBidder(self, itemId: int) -> int:
        ls = self.items[itemId]
        return -1 if not ls else ls[-1][1]


class Solution:

    def run(self):
        # Time Complexity: O(log(m))
        # Space Complexity: O(n)

        obj = AuctionSystem()
        obj.addBid(1, 7, 5)
        obj.addBid(2, 7, 6)
        assert obj.getHighestBidder(7) == 2
        obj.updateBid(1, 7, 8)
        assert obj.getHighestBidder(7) == 1
        obj.removeBid(2, 7)
        assert obj.getHighestBidder(7) == 1
        assert obj.getHighestBidder(3) == -1
