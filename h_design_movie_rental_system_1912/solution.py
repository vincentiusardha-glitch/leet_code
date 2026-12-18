# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1912.Design%20Movie%20Rental%20System
from collections import defaultdict
from sortedcontainers import SortedList


class MovieRentingSystem:

    def __init__(self, n: int, entries: list[list[int]]):
        self.available = defaultdict(lambda: SortedList())
        self.price_map = {}
        for shop, movie, price in entries:
            self.available[movie].add((price, shop))
            self.price_map[self.f(shop, movie)] = price
        self.rented = SortedList()

    def search(self, movie: int) -> list[int]:
        return [shop for _, shop in self.available[movie][:5]]

    def rent(self, shop: int, movie: int) -> None:
        price = self.price_map[self.f(shop, movie)]
        self.available[movie].remove((price, shop))
        self.rented.add((price, shop, movie))

    def drop(self, shop: int, movie: int) -> None:
        price = self.price_map[self.f(shop, movie)]
        self.rented.remove((price, shop, movie))
        self.available[movie].add((price, shop))

    def report(self) -> list[list[int]]:
        return [[shop, movie] for _, shop, movie in self.rented[:5]]

    def f(self, shop: int, movie: int) -> int:
        return shop << 30 | movie


class Solution:

    def run(self):
        # Time Complexity: O(q* log q)
        # Space Complexity: O(q)

        obj = MovieRentingSystem(
            3, [[0, 1, 5], [0, 2, 6], [0, 3, 7], [1, 1, 4], [1, 2, 7], [2, 1, 5]]
        )
        assert obj.search(1) == [1, 0, 2]
        obj.rent(0, 1)
        obj.rent(1, 2)
        assert obj.report() == [[0, 1], [1, 2]]
        obj.drop(1, 2)
        assert obj.search(2) == [0, 1]
        assert MovieRentingSystem(1, [[0, 1, 2]]).search(1) == [0]
