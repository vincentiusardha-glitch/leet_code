# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0200-0299/0201.Bitwise%20AND%20of%20Numbers%20Range


class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        while left < right:
            right &= right - 1
        return right

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(1)

        assert self.rangeBitwiseAnd(5, 7) == 4
        assert self.rangeBitwiseAnd(0, 0) == 0
        assert self.rangeBitwiseAnd(1, 2147483647) == 0
