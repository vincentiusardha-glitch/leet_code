# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1094.Car%20Pooling
from itertools import accumulate


class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        mx = max(e[2] for e in trips)
        d = [0] * (mx + 1)
        for x, f, t in trips:
            d[f] += x
            d[t] -= x
        return all(s <= capacity for s in accumulate(d))

    def run(self):
        # Time Complexity: O(n+D)
        # Space Complexity: O(D)

        assert self.carPooling([[2, 1, 5], [3, 3, 7]], 4) == False
        assert self.carPooling([[2, 1, 5], [3, 3, 7]], 5) == True
