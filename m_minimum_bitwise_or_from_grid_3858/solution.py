# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3858.Minimum%20Bitwise%20OR%20From%20Grid


class Solution:
    def minimumOR(self, grid: list[list[int]]) -> int:
        mx = max(map(max, grid))
        m = mx.bit_length()
        ans = 0
        for i in range(m - 1, -1, -1):
            mask = ans | ((1 << i) - 1)
            for row in grid:
                found = False
                for x in row:
                    if (x | mask) == mask:
                        found = True
                        break
                if not found:
                    ans |= 1 << i
                    break
        return ans

    def run(self):
        # Time Complexity: O(rows·cols·bits)
        # Space Complexity: O(1)

        assert self.minimumOR([[1, 5], [2, 4]]) == 3
        assert self.minimumOR([[3, 5], [6, 4]]) == 5
        assert self.minimumOR([[7, 9, 8]]) == 7
