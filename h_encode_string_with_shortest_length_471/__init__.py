"""
471. Encode String with Shortest Length

Encode repeated substrings as k[pattern] with nesting allowed. Return a shortest encoding, keeping the original if no shortening is possible.

Example 1:
Input: "aaaaa"
Output: "5[a]"

Example 2:
Input: "aaaa"
Output: "aaaa"

Explanation:
Five identical letters compress to four characters. Encoding four letters would not shorten the input.

Constraints:
    1 to 150 lowercase letters.
"""
