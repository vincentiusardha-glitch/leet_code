# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1200-1299/1239.Maximum%20Length%20of%20a%20Concatenated%20String%20with%20Unique%20Characters


class Solution:
    def maxLength(self, arr: list[str]) -> int:
        s = [0]
        for t in arr:
            x = 0
            for b in map(lambda c: ord(c) - 97, t):
                if x >> b & 1:
                    x = 0
                    break
                x |= 1 << b
            if x:
                s.extend((x | y) for y in s if (x & y) == 0)
        return max(x.bit_count() for x in s)

    def run(self):
        # Time Complexity: O(2^n+L)
        # Space Complexity: O(2^n)

        assert self.maxLength(['un', 'iq', 'ue']) == 4
        assert self.maxLength(['cha', 'r', 'act', 'ers']) == 6
        assert self.maxLength(['abcdefghijklmnopqrstuvwxyz']) == 26
