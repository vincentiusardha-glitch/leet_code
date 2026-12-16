class Solution:
    def romanToInt(self, s: str) -> int:
        if len(s) > 15 or len(s)==0:
            return
        denom_map = {"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}
        result = 0
        x = len(s)
        for i, c in enumerate(s):
            if i+1<x and denom_map[c] < denom_map[s[i+1]]:
                result -= denom_map[c]
            else:
                result += denom_map[c]
        return result

    def run(self):
        test_case = [("III", 3), ("LVIII",58), ("MCMXCIV", 1994)]
        for s, result in test_case:
            assert self.romanToInt(s) == result