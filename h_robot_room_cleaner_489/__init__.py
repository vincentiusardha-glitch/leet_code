"""
489. Robot Room Cleaner

Clean all accessible cells of an unknown room using only move, turnLeft, turnRight and clean. The robot starts facing up and blocked moves leave it in place.

Example 1:
Input: [[1,0],[1,1]], start (0,0)
Output: 3 cells cleaned

Example 2:
Input: [[1]], start (0,0)
Output: 1 cell cleaned

Explanation:
A wall forces a turn to reach the lower right. A one-cell room only needs its starting cell cleaned.

Constraints:
    1 to 100 rows and 1 to 200 columns. Walls surround the room and all open cells are connected.
"""
