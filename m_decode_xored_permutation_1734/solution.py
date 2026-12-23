# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1700-1799/1734.Decode%20XORed%20Permutation


class Solution:
    def decode(self, encoded: list[int]) -> list[int]:
        n = len(encoded) + 1
        a = b = 0
        for i in range(0, n - 1, 2):
            a ^= encoded[i]
        for i in range(1, n + 1):
            b ^= i
        perm = [0] * n
        perm[-1] = a ^ b
        for i in range(n - 2, -1, -1):
            perm[i] = encoded[i] ^ perm[i + 1]
        return perm

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.decode([3, 1]) == [1, 2, 3]
        assert self.decode([6, 5, 4, 6]) == [2, 4, 1, 5, 3]
