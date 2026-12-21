# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0923.3Sum%20With%20Multiplicity
from collections import Counter


class Solution:
    def threeSumMulti(self, arr: list[int], target: int) -> int:
        mod = 10**9 + 7
        cnt = Counter(arr)
        ans = 0
        for j, b in enumerate(arr):
            cnt[b] -= 1
            for a in arr[:j]:
                c = target - a - b
                ans = (ans + cnt[c]) % mod
        return ans

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.threeSumMulti([1, 1, 2, 2, 3, 3, 4, 4, 5, 5], 8) == 20
        assert self.threeSumMulti([1, 1, 2, 2, 2, 2], 5) == 12
        assert self.threeSumMulti([2, 1, 3], 6) == 1
