"""
411. Minimum Unique Word Abbreviation

Abbreviate disjoint nonadjacent runs in target by their lengths. Find a shortest abbreviation matching no dictionary word, counting each number or letter as one token. Return an empty string if impossible.

Example 1:
Input: "apple",["blade"]
Output: "a4"

Example 2:
Input: "apple",[]
Output: "5"

Explanation:
Keeping a excludes blade. With no competing word one number can replace all letters.

Constraints:
    Lowercase words of length 1 to 21. Up to 1000 dictionary words. The target length times log2(dictionary size) is at most 21 for nonempty dictionaries.
"""
