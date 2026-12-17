class Solution:
    def makeLargestSpecial(self, s: str) -> str:
        parts = []
        start = balance = 0
        for i, c in enumerate(s):
            balance += 1 if c == "1" else -1
            if balance == 0:
                parts.append("1" + self.makeLargestSpecial(s[start + 1 : i]) + "0")
                start = i + 1
        return "".join(sorted(parts, reverse=True))

    def run(self):
        # Time Complexity: O(n^2 log(n+1))
        # Space Complexity: O(n^2)

        assert self.makeLargestSpecial("11011000") == "11100100"
        assert self.makeLargestSpecial("10") == "10"
        assert self.makeLargestSpecial("101100") == "110010"
