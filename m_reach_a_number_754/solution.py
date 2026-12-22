# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0700-0799/0754.Reach%20a%20Number


class Solution:
    def reachNumber(self, target: int) -> int:
        target = abs(target)
        s = k = 0
        while 1:
            if s >= target and (s - target) % 2 == 0:
                return k
            k += 1
            s += k

    def run(self):
        # Time Complexity: O(sqrt(n))
        # Space Complexity: O(1)

        assert self.reachNumber(2) == 3
        assert self.reachNumber(3) == 2
