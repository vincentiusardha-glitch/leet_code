# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3300-3399/3387.Maximize%20Amount%20After%20Two%20Days%20of%20Conversions
from collections import defaultdict
from typing import Dict


class Solution:
    def maxAmount(
        self,
        initialCurrency: str,
        pairs1: list[list[str]],
        rates1: list[float],
        pairs2: list[list[str]],
        rates2: list[float],
    ) -> float:
        d1 = self.build(pairs1, rates1, initialCurrency)
        d2 = self.build(pairs2, rates2, initialCurrency)
        return max(d1.get(a, 0) / r2 for a, r2 in d2.items())

    def build(
        self, pairs: list[list[str]], rates: list[float], init: str
    ) -> Dict[str, float]:
        def dfs(a: str, v: float):
            d[a] = v
            for b, r in g[a]:
                if b not in d:
                    dfs(b, v * r)

        g = defaultdict(list)
        for (a, b), r in zip(pairs, rates):
            g[a].append((b, r))
            g[b].append((a, 1 / r))
        d = {}
        dfs(init, 1)
        return d

    def run(self):
        # Time Complexity: O(V+E)
        # Space Complexity: O(V+E)

        assert abs(self.maxAmount('EUR', [['EUR', 'USD'], ['USD', 'JPY']], [2.0, 3.0], [['JPY', 'USD'], ['USD', 'CHF'], ['CHF', 'EUR']], [4.0, 5.0, 6.0]) - 720.0) < 1e-5
        assert abs(self.maxAmount('NGN', [['NGN', 'EUR']], [9.0], [['NGN', 'EUR']], [6.0]) - 1.5) < 1e-5
        assert abs(self.maxAmount('USD', [['USD', 'EUR']], [1.0], [['EUR', 'JPY']], [10.0]) - 1.0) < 1e-5
