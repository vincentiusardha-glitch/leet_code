class Solution:
    def numberToWords(self, num: int) -> str:
        small = "Zero One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve Thirteen Fourteen Fifteen Sixteen Seventeen Eighteen Nineteen".split()
        tens = "Zero Ten Twenty Thirty Forty Fifty Sixty Seventy Eighty Ninety".split()
        if not num:
            return small[0]
        parts = []
        for unit in ("Billion", "Million", "Thousand", ""):
            scale = {"Billion": 10**9, "Million": 10**6, "Thousand": 1000, "": 1}[unit]
            group, num = divmod(num, scale)
            if not group:
                continue
            hundreds, rest = divmod(group, 100)
            if hundreds:
                parts.extend([small[hundreds], "Hundred"])
            if rest >= 20:
                parts.append(tens[rest // 10])
                rest %= 10
            if rest:
                parts.append(small[rest])
            if unit:
                parts.append(unit)
        return " ".join(parts)

    def run(self):
        # Time Complexity: O(1) for 32-bit integers
        # Space Complexity: O(1)

        assert self.numberToWords(123) == "One Hundred Twenty Three"
        assert self.numberToWords(1000001) == "One Million One"
        assert self.numberToWords(0) == "Zero"
        assert (
            self.numberToWords(2010010010) == "Two Billion Ten Million Ten Thousand Ten"
        )
