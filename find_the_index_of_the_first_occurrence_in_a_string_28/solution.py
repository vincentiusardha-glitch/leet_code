"""
Given two strings needle and haystack,
return the index of the first occurrence of needle in haystack,
or -1 if needle is not part of haystack.

Example 1:
Input: haystack = "sadbutsad", needle = "sad"
Output: 0
Explanation: "sad" occurs at index 0 and 6.
The first occurrence is at index 0, so we return 0.

Example 2:
Input: haystack = "leetcode", needle = "leeto"
Output: -1
Explanation: "leeto" did not occur in "leetcode", so we return -1.

Constraints:
1 <= haystack.length, needle.length <= 104
haystack and needle consist of only lowercase English characters.


"""
import os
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