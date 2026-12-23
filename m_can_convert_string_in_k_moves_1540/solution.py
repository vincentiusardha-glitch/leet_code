# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1500-1599/1540.Can%20Convert%20String%20in%20K%20Moves


class Solution:
    def canConvertString(self, s: str, t: str, k: int) -> bool:
        if len(s) != len(t):
            return False
        cnt = [0] * 26
        for a, b in zip(s, t):
            x = (ord(b) - ord(a) + 26) % 26
            cnt[x] += 1
        for i in range(1, 26):
            if i + 26 * (cnt[i] - 1) > k:
                return False
        return True

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.canConvertString('input', 'ouput', 9) == True
        assert self.canConvertString('abc', 'bcd', 10) == False
        assert self.canConvertString('aab', 'bbb', 27) == True
