# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1357.Apply%20Discount%20Every%20n%20Orders


class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.i = 0
        self.n = n
        self.discount = discount
        self.d = {a: b for a, b in zip(products, prices)}

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.i = (self.i + 1) % self.n
        x = sum(self.d[a] * b for a, b in zip(product, amount))
        if self.i == 0:
            return x - (self.discount * x) / 100
        return x


class Solution:

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        obj = Cashier(3, 50, [1, 2, 3, 4, 5, 6, 7], [100, 200, 300, 400, 300, 200, 100])
        assert obj.getBill([1, 2], [1, 2]) == 500.0
        assert obj.getBill([3, 7], [10, 10]) == 4000.0
        assert obj.getBill([1, 2, 3, 4, 5, 6, 7], [1, 1, 1, 1, 1, 1, 1]) == 800.0
        assert obj.getBill([4], [10]) == 4000.0
        assert obj.getBill([7, 3], [10, 10]) == 4000.0
        assert obj.getBill([7, 5, 3, 1, 6, 4, 2], [10, 10, 10, 9, 9, 9, 7]) == 7350.0
        assert obj.getBill([2, 3, 5], [5, 3, 2]) == 2500.0
