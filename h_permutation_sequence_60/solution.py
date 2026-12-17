from math import factorial


class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        digits = list(map(str, range(1, n + 1)))
        answer = []
        k -= 1
        while digits:
            index, k = divmod(k, factorial(len(digits) - 1))
            answer.append(digits.pop(index))
        return "".join(answer)

    def run(self):
        # Time Complexity: O(n^2)
        # Space Complexity: O(n)

        assert self.getPermutation(3, 3) == "213"
        assert self.getPermutation(3, 6) == "321"
        assert self.getPermutation(1, 1) == "1"
