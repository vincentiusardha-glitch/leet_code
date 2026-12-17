"""
158. Read N Characters Given read4 II - Call Multiple Times

Read up to n characters into buf using read4 across repeated calls without losing unread characters.

Example 1:
Input: "abcde", reads 1,4
Output: ["a","bcde"]

Example 2:
Input: "a", reads 1,2
Output: ["a",""]

Explanation:
After reading a, the buffered bcd precedes the next block. At EOF no characters remain.

Constraints:
    File length up to 500, 1 <= n <= 1000 per call.
"""
