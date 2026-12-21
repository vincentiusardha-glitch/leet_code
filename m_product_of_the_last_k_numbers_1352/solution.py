# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1352.Product%20of%20the%20Last%20K%20Numbers


class ProductOfNumbers:
    def __init__(self):
        self.s = [1]

    def add(self, num: int) -> None:
        if num == 0:
            self.s = [1]
            return
        self.s.append(self.s[-1] * num)

    def getProduct(self, k: int) -> int:
        return 0 if len(self.s) <= k else self.s[-1] // self.s[-k - 1]


class Solution:

    def run(self):
        # Time Complexity: O(1)
        # Space Complexity: O(n)

        obj = ProductOfNumbers()
        obj.add(3)
        obj.add(0)
        obj.add(2)
        obj.add(5)
        obj.add(4)
        assert obj.getProduct(2) == 20
        assert obj.getProduct(3) == 40
        assert obj.getProduct(4) == 0
        obj.add(8)
        assert obj.getProduct(2) == 32
