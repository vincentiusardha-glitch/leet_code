"""
715. Range Module

Track half-open real intervals with add, remove and query operations. A query requires complete coverage.

Example 1:
Input: add [10,20), remove [14,16), query [10,14)
Output: True

Example 2:
Input: then query [13,17)
Output: False

Explanation:
Removing the middle preserves both flanks and breaks any interval crossing the gap.

Constraints:
    Up to 10000 operations, 1 <= left < right <= 10^9.
"""
