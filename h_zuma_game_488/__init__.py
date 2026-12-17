"""
488. Zuma Game

Insert hand balls anywhere in a stable row. Each group of at least three equal adjacent colors vanishes, repeatedly. Minimize insertions to clear the row or return -1.

Example 1:
Input: "WRRBBW","RB"
Output: -1

Example 2:
Input: "WWRRBBWW","WRBRW"
Output: 2

Explanation:
One red and one blue cannot clear all colors in the first row. In the second, completing the red and blue groups triggers a cascade.

Constraints:
    Board length 1 to 16, hand length 1 to 5. Colors are R,Y,B,G,W. Initially no group can vanish.
"""
