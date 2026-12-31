# Problem reference: Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3922.Minimum%20Flips%20to%20Make%20Binary%20String%20Coherent


class Solution:
    def minFlips(self, s: str) -> int:
        # With two ones and any zeros, the ones must be the two endpoints.
        ones = s.count("1")
        return min(max(0, ones - 1), len(s) - ones,
                   s[1:-1].count("1") + int(s[0] == "0") + int(s[-1] == "0"))

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.minFlips('1010') == 1
        assert self.minFlips('0110') == 1
        assert self.minFlips('1000') == 0
