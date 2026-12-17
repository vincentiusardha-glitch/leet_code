"""
218. The Skyline Problem

Given buildings [left,right,height], return [x,height] at each visible skyline change in increasing x, ending at zero.

Example 1:
Input: [[1,4,2],[2,5,3]]
Output: [[1,2],[2,3],[5,0]]

Example 2:
Input: [[0,1,3],[1,2,3]]
Output: [[0,3],[2,0]]

Explanation:
The taller second building hides the end of the first. Touching equal heights merge.

Constraints:
    1 to 10000 buildings sorted by left edge. 0 <= left < right <= 2^31-1, positive 32-bit heights.
"""
