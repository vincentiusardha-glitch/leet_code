from collections import Counter, defaultdict, deque


class Solution:
    def minTransfers(self, transactions: list[list[int]]) -> int:
        net = Counter()
        for a, b, value in transactions:
            net[a] -= value
            net[b] += value
        balances = [x for x in net.values() if x]
        # Each independent zero-sum group saves one transfer.
        groups = [0] * (1 << len(balances))
        for mask in range(1, len(groups)):
            total = 0
            for i, x in enumerate(balances):
                if mask >> i & 1:
                    total += x
                    groups[mask] = max(groups[mask], groups[mask ^ (1 << i)])
            if total == 0:
                groups[mask] += 1
        return len(balances) - groups[-1]

    def run(self):
        # Time Complexity: O(t + p * 2^p) for t transfers and p nonzero balances
        # Space Complexity: O(2^p + t)

        assert self.minTransfers([[0, 1, 10], [2, 0, 5]]) == 2
        assert self.minTransfers([[0, 1, 5], [1, 0, 5]]) == 0
        assert self.minTransfers([[0, 1, 10], [1, 0, 1], [1, 2, 5], [2, 0, 5]]) == 1
