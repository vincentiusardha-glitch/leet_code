# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2337.Move%20Pieces%20to%20Obtain%20a%20String


class Solution:
    def canChange(self, start: str, target: str) -> bool:
        a = [(v, i) for i, v in enumerate(start) if v != '_']
        b = [(v, i) for i, v in enumerate(target) if v != '_']
        if len(a) != len(b):
            return False
        for (c, i), (d, j) in zip(a, b):
            if c != d:
                return False
            if c == 'L' and i < j:
                return False
            if c == 'R' and i > j:
                return False
        return True

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.canChange('_L__R__R_', 'L______RR') == True
        assert self.canChange('R_L_', '__LR') == False
        assert self.canChange('_R', 'R_') == False
