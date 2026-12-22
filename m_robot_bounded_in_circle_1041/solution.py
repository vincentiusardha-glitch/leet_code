# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1041.Robot%20Bounded%20In%20Circle


class Solution:
    def isRobotBounded(self, instructions: str) -> bool:
        k = 0
        dist = [0] * 4
        for c in instructions:
            if c == 'L':
                k = (k + 1) % 4
            elif c == 'R':
                k = (k + 3) % 4
            else:
                dist[k] += 1
        return (dist[0] == dist[2] and dist[1] == dist[3]) or k != 0

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.isRobotBounded('GGLLGG') == True
        assert self.isRobotBounded('GG') == False
        assert self.isRobotBounded('GL') == True
