# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2151.Maximum%20Good%20People%20Based%20on%20Statements


class Solution:
    def maximumGood(self, statements: list[list[int]]) -> int:
        def check(mask: int) -> int:
            cnt = 0
            for i, row in enumerate(statements):
                if mask >> i & 1:
                    for j, x in enumerate(row):
                        if x < 2 and (mask >> j & 1) != x:
                            return 0
                    cnt += 1
            return cnt

        return max(check(i) for i in range(1, 1 << len(statements)))

    def run(self):
        # Time Complexity: O(n^2*2^n)
        # Space Complexity: O(n)

        assert self.maximumGood([[2, 1, 2], [1, 2, 2], [2, 0, 2]]) == 2
        assert self.maximumGood([[2, 0], [0, 2]]) == 1
