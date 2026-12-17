"""
936. Stamping The Sequence

Starting with question marks, overwrite intervals with stamp to obtain target. Return at most ten times the target length in starting indices, or an empty list if impossible.

Example 1:
Input: "abc","ababc"
Output: [0,2]

Example 2:
Input: "ab","aa"
Output: []

Explanation:
Stamp at 0 then at 2 to overwrite the middle c. No stamp ending in b can leave a final a.

Constraints:
    Lowercase letters with 1 <= stamp length m <= target length n <= 1000.
"""
