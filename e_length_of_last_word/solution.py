class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        n = len(s) -1
        result = 0
        right = n
        for i in range(n, -1, -1):
            if s[i] == " ":
                if right > i and result !=0:
                    break
                right = i
                continue
            result +=1
        return result

    def run (self):
        test_case = [
            ("Hello World", 5),
            ( "   fly me   to   the moon  ", 4),
            ("luffy is still joyboy", 6)
        ]
        for s, result in test_case:
            assert self.lengthOfLastWord(s) == result