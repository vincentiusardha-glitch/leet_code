# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1100-1199/1104.Path%20In%20Zigzag%20Labelled%20Binary%20Tree


class Solution:
    def pathInZigZagTree(self, label: int) -> list[int]:
        x = i = 1
        while (x << 1) <= label:
            x <<= 1
            i += 1
        ans = [0] * i
        while i:
            ans[i - 1] = label
            label = ((1 << (i - 1)) + (1 << i) - 1 - label) >> 1
            i -= 1
        return ans

    def run(self):
        # Time Complexity: O(log(n))
        # Space Complexity: O(log(n))

        assert self.pathInZigZagTree(14) == [1, 3, 4, 14]
        assert self.pathInZigZagTree(26) == [1, 2, 6, 10, 26]
