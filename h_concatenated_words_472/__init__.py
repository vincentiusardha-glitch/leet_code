"""
472. Concatenated Words

Return all dictionary words formed by joining at least two shorter dictionary words, allowing reuse.

Example 1:
Input: ["cat","cats","dog","catsdog","dogcat"]
Output: ["catsdog","dogcat"]

Example 2:
Input: ["a"]
Output: []

Explanation:
catsdog joins cats and dog. A lone word cannot use itself as a shorter piece.

Constraints:
    1 to 10000 distinct lowercase words of length 1 to 30, total length at most 100000.
"""
