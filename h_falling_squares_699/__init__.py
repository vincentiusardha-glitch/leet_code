"""
699. Falling Squares

Drop squares [left,side] vertically onto the ground or earlier squares. Report the maximum height after every drop. Touching edges give no support.

Example 1:
Input: [[1,2],[2,3],[6,1]]
Output: [2,5,5]

Example 2:
Input: [[1,2],[3,2]]
Output: [2,2]

Explanation:
The first two overlap and stack to five. Adjacent squares stay on the ground.

Constraints:
    Up to 1000 squares, left from 1 to 10^8 and side from 1 to 10^6.
"""
