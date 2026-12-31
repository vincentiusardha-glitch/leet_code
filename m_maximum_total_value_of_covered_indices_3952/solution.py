# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3952.Maximum%20Total%20Value%20of%20Covered%20Indices
from math import inf


class Solution:
    def maxTotal(self, nums: list[int], s: str) -> int:
        empty, full = 0, -inf
        for i, bit in enumerate(s):
            if bit == "0":
                empty, full = max(empty, full), -inf
            else:
                stay = max(empty, full) + nums[i]
                empty = max(full, empty + nums[i - 1]) if i else -inf
                full = stay
        return max(empty, full)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maxTotal([9, 2, 6, 1], '0101') == 15
        assert self.maxTotal([5, 1, 4], '001') == 4
        assert self.maxTotal([9, 3, 5], '011') == 14
