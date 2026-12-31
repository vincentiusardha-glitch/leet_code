# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3932.Count%20K-th%20Roots%20in%20a%20Range
from itertools import count


class Solution:
    def countKthRoots(self, l: int, r: int, k: int) -> int:
        if k == 1:
            return r - l + 1
        ans = 0
        for x in count():
            y = x**k
            if y > r:
                break
            if l <= y <= r:
                ans += 1
        return ans

    def run(self):
        # Time Complexity: O(r^(1/k)·log(k))
        # Space Complexity: O(1)

        assert self.countKthRoots(1, 9, 3) == 2
        assert self.countKthRoots(8, 30, 2) == 3
