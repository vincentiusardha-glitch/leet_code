class Solution:
    def uniqueLetterString(self, s: str) -> int:
        last = {}
        answer = ending = 0
        for i, c in enumerate(s):
            a, b = last.get(c, (-1, -1))
            ending += (i - b) - (b - a)
            answer += ending
            last[c] = (b, i)
        return answer

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1 for uppercase alphabet)

        assert self.uniqueLetterString("ABC") == 10
        assert self.uniqueLetterString("ABA") == 8
        assert self.uniqueLetterString("AAAA") == 4
