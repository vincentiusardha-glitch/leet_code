"""
782. Transform to Chessboard

Minimize whole-row or whole-column swaps needed to make a binary square alternate along both axes. Return -1 if impossible.

Example 1:
Input: [[0,1,1,0],[0,1,1,0],[1,0,0,1],[1,0,0,1]]
Output: 2

Example 2:
Input: [[1,0],[1,0]]
Output: -1

Explanation:
One row swap and one column swap fix the first board. Identical rows in a two-row board cannot alternate.

Constraints:
    2 <= side n <= 30.
"""
