class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        result = -1
        n = len(needle)
        for i in range(len(haystack)):
            if haystack[i:(i+n)] == needle:
                return i
        return result

    def run(self):
        test_case = [
            ("hello", "ll", 2),
            ("sadbutsad","sad",0),
            ("leetcode", "leeto", -1),
        ]

        for haystack, needle, result in test_case:
            assert result == self.strStr(haystack, needle)