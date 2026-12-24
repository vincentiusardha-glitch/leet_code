# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2800-2899/2857.Count%20Pairs%20of%20Points%20With%20Distance%20k
from collections import Counter


class Solution:
    def countPairs(self, coordinates: list[list[int]], k: int) -> int:
        cnt = Counter()
        ans = 0
        for x2, y2 in coordinates:
            for a in range(k + 1):
                b = k - a
                x1, y1 = a ^ x2, b ^ y2
                ans += cnt[(x1, y1)]
            cnt[(x2, y2)] += 1
        return ans

    def run(self):
        # Time Complexity: O(nk)
        # Space Complexity: O(n)

        assert self.countPairs([[1, 2], [4, 2], [1, 3], [5, 2]], 5) == 2
        assert self.countPairs([[1, 3], [1, 3], [1, 3], [1, 3], [1, 3]], 0) == 10
