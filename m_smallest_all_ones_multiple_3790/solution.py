# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3790.Smallest%20All-Ones%20Multiple


class Solution:
    def minAllOneMultiple(self, k: int) -> int:
        if k % 2 == 0:
            return -1
        x = 1 % k
        ans = 1
        for _ in range(k):
            x = (x * 10 + 1) % k
            ans += 1
            if x == 0:
                return ans
        return -1

    def run(self):
        # Time Complexity: O(k)
        # Space Complexity: O(1)

        assert self.minAllOneMultiple(3) == 3
        assert self.minAllOneMultiple(7) == 6
        assert self.minAllOneMultiple(2) == -1
