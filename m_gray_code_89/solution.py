# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0089.Gray%20Code


class Solution:
    def grayCode(self, n: int) -> list[int]:
        return [i ^ (i >> 1) for i in range(1 << n)]

    def run(self):
        # Time Complexity: O(2^n)
        # Space Complexity: O(2^n)

        assert self.grayCode(2) == [0, 1, 3, 2]
        assert self.grayCode(1) == [0, 1]
