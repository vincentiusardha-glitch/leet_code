class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        s = str(x)
        return s == s[::-1]

    def run(self):
        test_case = [
            (121, True), (-121, False), (10, False)
        ]
        for x, result in test_case:
            assert self.isPalindrome(x) == result