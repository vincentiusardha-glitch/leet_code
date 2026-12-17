"""
391. Perfect Rectangle

Decide whether axis-aligned rectangles cover a single rectangle exactly once, without overlaps or gaps. Each is [left,bottom,right,top].

Example 1:
Input: [[0,0,1,1],[1,0,2,1]]
Output: True

Example 2:
Input: [[0,0,1,1],[2,0,3,1]]
Output: False

Explanation:
The first pair shares a full edge. The second leaves an uncovered strip.

Constraints:
    1 to 20000 positive-area rectangles with integer coordinates of magnitude at most 100000.
"""
