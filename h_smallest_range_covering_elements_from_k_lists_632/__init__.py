"""
632. Smallest Range Covering Elements from K Lists

Find the shortest inclusive integer range meeting every sorted list. Prefer the smaller left endpoint on ties.

Example 1:
Input: [[1,5],[4,9]]
Output: [4,5]

Example 2:
Input: [[2],[1,2],[2,4]]
Output: [2,2]

Explanation:
The interval 4 to 5 hits both lists. A common element allows zero width.

Constraints:
    1 to 3500 nonempty lists, up to 50 integers each.
"""
