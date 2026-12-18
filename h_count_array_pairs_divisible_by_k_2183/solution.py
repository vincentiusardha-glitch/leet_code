from math import gcd
from collections import Counter


class Solution:
    def countPairs(self, nums: list[int], k: int) -> int:
        counts = Counter()
        total = 0
        for v in nums:
            factor = gcd(v, k)
            required = k // factor
            total += sum(count for d, count in counts.items() if d % required == 0)
            counts[factor] += 1
        return total

    def run(self):
        # Time Complexity: O(n*(d+ log k))
        # Space Complexity: O(d)

        assert self.countPairs([1, 2, 3, 4, 5], 2) == 7
        assert self.countPairs([1, 2, 3, 4], 5) == 0
