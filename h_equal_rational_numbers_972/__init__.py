"""
972. Equal Rational Numbers

Compare two nonnegative decimal strings exactly. Digits in parentheses repeat indefinitely after the decimal prefix.

Example 1:
Input: "0.(9)","1."
Output: True

Example 2:
Input: "0.5(25)","0.52(52)"
Output: True

Explanation:
Repeating nines complete the next integer. Moving a repeating digit into the prefix preserves the value.

Constraints:
    Integer part 1 to 4 digits. Fractional prefix and repeating block each at most 4 digits.
"""
