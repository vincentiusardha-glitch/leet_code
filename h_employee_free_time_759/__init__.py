"""
759. Employee Free Time

Given sorted disjoint work intervals per employee, list finite positive-length gaps when everyone is free.

Example 1:
Input: [[[1,2],[4,6]],[[2,3]]]
Output: [[3,4]]

Example 2:
Input: [[[1,2]],[[2,3]]]
Output: []

Explanation:
Work covers 1 through 3 and resumes at 4. Touching shifts create no positive gap.

Constraints:
    1 to 50 employees with 1 to 50 intervals each, endpoints from 0 to 10^8.
"""
