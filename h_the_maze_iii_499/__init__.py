"""
499. The Maze III

Roll a ball until it hits a wall or falls into a hole. Minimize cells traveled, breaking ties by the lexicographically smallest direction string using d,l,r,u. Return impossible if unreachable.

Example 1:
Input: [[0,0],[0,0]],[0,0],[1,1]
Output: "dr"

Example 2:
Input: [[0,1,0]],[0,0],[0,2]
Output: "impossible"

Explanation:
Down then right wins the tie against right then down. A wall can block all routes.

Constraints:
    Grid dimensions up to 100 by 100, zero for open cells and one for walls. Ball and hole are distinct open cells.
"""
