# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1169.Invalid%20Transactions
from collections import defaultdict


class Solution:
    def invalidTransactions(self, transactions: list[str]) -> list[str]:
        d = defaultdict(list)
        idx = set()
        for i, x in enumerate(transactions):
            name, time, amount, city = x.split(",")
            time, amount = int(time), int(amount)
            d[name].append((time, city, i))
            if amount > 1000:
                idx.add(i)
            for t, c, j in d[name]:
                if c != city and abs(time - t) <= 60:
                    idx.add(i)
                    idx.add(j)
        return [transactions[i] for i in idx]

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert sorted(self.invalidTransactions(['alice,20,800,mtv', 'alice,50,100,beijing'])) == sorted(['alice,20,800,mtv', 'alice,50,100,beijing'])
        assert sorted(self.invalidTransactions(['alice,20,800,mtv', 'alice,50,1200,mtv'])) == sorted(['alice,50,1200,mtv'])
        assert sorted(self.invalidTransactions(['alice,20,800,mtv', 'bob,50,1200,mtv'])) == sorted(['bob,50,1200,mtv'])
