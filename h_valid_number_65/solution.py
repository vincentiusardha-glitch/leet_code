class Solution:
    def isNumber(self, s: str) -> bool:
        digit = dot = exponent = False
        for i, c in enumerate(s):
            if c.isdigit():
                digit = True
            elif c in "+-":
                if i and s[i - 1] not in "eE":
                    return False
            elif c == "." and not dot and not exponent:
                dot = True
            elif c in "eE" and digit and not exponent:
                digit = False
                exponent = True
            else:
                return False
        return digit

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert self.isNumber("-.5E+2") == True
        assert self.isNumber("2e-") == False
        assert self.isNumber("3.") == True
        assert self.isNumber(".") == False
        assert self.isNumber("1e2.3") == False
