"""
Determine whether the entire string s matches pattern p.
A dot matches any single character, while an asterisk repeats the preceding token zero or more times.

Example 1:
Input: s = "aa", p = "a"
Output: False

Example 2:
Input: s = "aa", p = "a*"
Output: True

Example 3:
Input: s = "ab", p = ".*"
Output: True

Explanation:
A single a cannot cover aa. The star allows two copies, and .* matches ab.

Constraints:
    1 <= len(s), len(p) <= 20
    s contains lowercase English letters.
    p contains lowercase English letters, dots and asterisks.
    Each asterisk has a valid preceding token.
"""
