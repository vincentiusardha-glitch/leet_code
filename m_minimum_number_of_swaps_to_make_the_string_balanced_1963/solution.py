# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1900-1999/1963.Minimum%20Number%20of%20Swaps%20to%20Make%20the%20String%20Balanced


class Solution:
    def minSwaps(self, s: str) -> int:
        x = 0
        for c in s:
            if c == "[":
                x += 1
            elif x:
                x -= 1
        return (x + 1) >> 1

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minSwaps('][][') == 1
        assert self.minSwaps(']]][[[') == 2
        assert self.minSwaps('[]') == 0
