"""
527. Word Abbreviation

Abbreviate each word with its first letter, omitted count and last letter. Increase prefixes for collisions until distinct. Keep words that would not become shorter.

Example 1:
Input: ["internal","interval","like"]
Output: ["internal","interval","l2e"]

Example 2:
Input: ["dog","cat"]
Output: ["dog","cat"]

Explanation:
Internal and interval share intern, so neither can shrink. A unique four-letter word can omit two letters.

Constraints:
    1 to 400 distinct lowercase words, each of length 2 to 400.
"""
