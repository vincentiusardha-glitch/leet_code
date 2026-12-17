"""
810. Chalkboard XOR Game

Players alternate deleting a number. Making the remaining XOR zero loses. Starting a turn at zero wins. Does the first player win with perfect play?

Example 1:
Input: [1,1,2]
Output: False

Example 2:
Input: [1,1]
Output: True

Explanation:
With odd size and nonzero XOR the opponent can force a loss. Equal numbers initially cancel.

Constraints:
    1 to 1000 numbers from 0 to 65535.
"""
