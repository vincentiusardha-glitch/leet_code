# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0901.Online%20Stock%20Span


class StockSpanner:
    def __init__(self):
        self.stk = []

    def next(self, price: int) -> int:
        cnt = 1
        while self.stk and self.stk[-1][0] <= price:
            cnt += self.stk.pop()[1]
        self.stk.append((price, cnt))
        return cnt


class Solution:

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        obj = StockSpanner()
        assert obj.next(100) == 1
        assert obj.next(80) == 1
        assert obj.next(60) == 1
        assert obj.next(70) == 2
        assert obj.next(60) == 1
        assert obj.next(75) == 4
        assert obj.next(85) == 6
