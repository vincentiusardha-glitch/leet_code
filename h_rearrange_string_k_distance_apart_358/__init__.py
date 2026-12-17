"""
358. Rearrange String k Distance Apart

Rearrange s so equal letters are at least k indices apart. Return any valid arrangement or the empty string if impossible.

Example 1:
Input: "aabbcc",3
Output: "abcabc"

Example 2:
Input: "aaabc",3
Output: ""

Explanation:
Repeating abc keeps each pair three positions apart. Three copies of a cannot fit five positions at distance three.

Constraints:
    1 <= len(s) <= 300000, lowercase letters, 0 <= k <= len(s).
"""
