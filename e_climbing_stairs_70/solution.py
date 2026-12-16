class Solution:
    def climbStairs(self, n: int) -> int:
        if n <=3: return n

        a, b = 1, 2
        for _ in range(3, n + 1):
            a, b = b, a + b
        return b

    def run(self):
        test_case =[(2,2),(3,3)]
        for n, result in test_case:
            assert self.climbStairs(n) == result
