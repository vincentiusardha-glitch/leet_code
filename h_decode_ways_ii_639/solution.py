class Solution:
    def numDecodings(self, s: str) -> int:
        older, prev = 0, 1
        last = ""
        for c in s:
            single = 9 if c == "*" else int(c != "0")
            pair = 0
            if last in ("1", "*"):
                pair += 9 if c == "*" else 1
            if last in ("2", "*"):
                pair += 6 if c == "*" else int(c <= "6")
            older, prev = prev, (single * prev + pair * older) % 1000000007
            last = c
        return prev

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.numDecodings("*") == 9
        assert self.numDecodings("1*") == 18
        assert self.numDecodings("**") == 96
        assert self.numDecodings("*0") == 2
        assert self.numDecodings("0") == 0
