"""
352. Data Stream as Disjoint Intervals

Summarize all integers seen so far as sorted disjoint closed intervals, merging consecutive values.

Example 1:
Input: add 1,3
Output: [[1,1],[3,3]]

Example 2:
Input: add 1,3,2,2
Output: [[1,3]]

Explanation:
The gap at 2 separates two ranges. Adding 2 joins them and duplicates have no effect.

Constraints:
    0 <= value <= 10000, at most 30000 operations including at most 100 interval queries.
"""
