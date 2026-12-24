# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2900-2999/2939.Maximum%20Xor%20Product


class Solution:
    def maximumXorProduct(self, a: int, b: int, n: int) -> int:
        mod = 10**9 + 7
        ax, bx = (a >> n) << n, (b >> n) << n
        for i in range(n - 1, -1, -1):
            x = a >> i & 1
            y = b >> i & 1
            if x == y:
                ax |= 1 << i
                bx |= 1 << i
            elif ax > bx:
                bx |= 1 << i
            else:
                ax |= 1 << i
        return ax * bx % mod

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.maximumXorProduct(12, 5, 4) == 98
        assert self.maximumXorProduct(6, 7, 5) == 930
        assert self.maximumXorProduct(1, 6, 3) == 12
