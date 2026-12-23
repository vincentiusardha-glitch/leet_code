# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1497.Check%20If%20Array%20Pairs%20Are%20Divisible%20by%20k
from collections import Counter


class Solution:
    def canArrange(self, arr: list[int], k: int) -> bool:
        cnt = Counter(x % k for x in arr)
        return cnt[0] % 2 == 0 and all(cnt[i] == cnt[k - i] for i in range(1, k))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(k)

        assert self.canArrange([1, 2, 3, 4, 5, 10, 6, 7, 8, 9], 5) == True
        assert self.canArrange([1, 2, 3, 4, 5, 6], 7) == True
        assert self.canArrange([1, 2, 3, 4, 5, 6], 10) == False
