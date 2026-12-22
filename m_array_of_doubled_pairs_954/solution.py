# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0900-0999/0954.Array%20of%20Doubled%20Pairs
from collections import Counter


class Solution:
    def canReorderDoubled(self, arr: list[int]) -> bool:
        freq = Counter(arr)
        if freq[0] & 1:
            return False
        for x in sorted(freq, key=abs):
            if freq[x << 1] < freq[x]:
                return False
            freq[x << 1] -= freq[x]
        return True

    def run(self):
        # Time Complexity: O(n*log(n))
        # Space Complexity: O(n)

        assert self.canReorderDoubled([3, 1, 3, 6]) == False
        assert self.canReorderDoubled([2, 1, 2, 6]) == False
        assert self.canReorderDoubled([4, -2, 2, -4]) == True
