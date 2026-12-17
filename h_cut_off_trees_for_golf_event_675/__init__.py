"""
675. Cut Off Trees for Golf Event

Walk from the top left through positive cells, cutting trees above height 1 in ascending order. Return minimum orthogonal steps or -1 if unreachable.

Example 1:
Input: [[1,2,3],[0,0,4],[7,6,5]]
Output: 6

Example 2:
Input: [[1,2],[0,0],[3,1]]
Output: -1

Explanation:
Following the perimeter visits each tree in order. A blocked row separates the last tree.

Constraints:
    Up to 50 by 50 cells with distinct tree heights and zero obstacles.
"""
