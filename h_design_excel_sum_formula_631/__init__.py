"""
631. Design Excel Sum Formula

Support setting, reading and summing cells in a zero-filled sheet. Formulas reference cells or inclusive ranges, count overlaps and stay live until overwritten.

Example 1:
Input: A1=2, B2=sum(A1,A1:B1)
Output: 4

Example 2:
Input: then A1=3, get B2
Output: 6

Explanation:
A1 appears twice in the overlapping range. Changing A1 updates the formula automatically.

Constraints:
    Up to 26 rows and columns, 100 operations, no cycles.
"""
