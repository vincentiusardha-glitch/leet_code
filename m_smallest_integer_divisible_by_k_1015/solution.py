# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1015.Smallest%20Integer%20Divisible%20by%20K


class Solution:
    def smallestRepunitDivByK(self, k: int) -> int:
        n = 1 % k
        for i in range(1, k + 1):
            if n == 0:
                return i
            n = (n * 10 + 1) % k
        return -1

    def run(self):
        # Time Complexity: O(k)
        # Space Complexity: O(1)

        assert self.smallestRepunitDivByK(1) == 1
        assert self.smallestRepunitDivByK(2) == -1
        assert self.smallestRepunitDivByK(3) == 3
