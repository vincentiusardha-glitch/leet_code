# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2125.Number%20of%20Laser%20Beams%20in%20a%20Bank


class Solution:
    def numberOfBeams(self, bank: list[str]) -> int:
        ans = pre = 0
        for row in bank:
            if (cur := row.count("1")) > 0:
                ans += pre * cur
                pre = cur
        return ans

    def run(self):
        # Time Complexity: O(mn)
        # Space Complexity: O(1)

        assert self.numberOfBeams(['011001', '000000', '010100', '001000']) == 8
        assert self.numberOfBeams(['000', '111', '000']) == 0
