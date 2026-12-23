# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1400-1499/1492.The%20kth%20Factor%20of%20n


class Solution:
    def kthFactor(self, n: int, k: int) -> int:
        for i in range(1, n + 1):
            if n % i == 0:
                k -= 1
                if k == 0:
                    return i
        return -1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.kthFactor(12, 3) == 3
        assert self.kthFactor(7, 2) == 7
        assert self.kthFactor(4, 4) == -1
