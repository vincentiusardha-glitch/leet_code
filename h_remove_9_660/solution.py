class Solution:
    def newInteger(self, n: int) -> int:
        answer = 0
        place = 1
        while n:
            n, digit = divmod(n, 9)
            answer += digit * place
            place *= 10
        return answer

    def run(self):
        # Time Complexity: O(log n)
        # Space Complexity: O(1)

        assert self.newInteger(9) == 10
        assert self.newInteger(8) == 8
        assert self.newInteger(81) == 100
