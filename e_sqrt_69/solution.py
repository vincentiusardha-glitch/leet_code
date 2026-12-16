class Solution:
    def mySqrt(self, x: int) -> int:
        if x < 2: return x
        r = x
        while r * r > x:
            r = (r + x // r) // 2
        return r

    def run(self):
        test_case = [(4,2),(8,2)]
        for x, result in test_case:
            assert self.mySqrt(x) == result