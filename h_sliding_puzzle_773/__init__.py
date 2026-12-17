"""
773. Sliding Puzzle

Slide zero into neighboring cells until the board reads 1,2,3,4,5,0 in row order. Return the fewest moves or -1.

Example 1:
Input: [[1,2,3],[4,0,5]]
Output: 1

Example 2:
Input: [[1,2,3],[5,4,0]]
Output: -1

Explanation:
The first board needs one swap. Exchanging two nonzero tiles alone cannot be undone.

Constraints:
    A 2 by 3 board containing each digit 0 through 5 once.
"""
