"""
282. Expression Add Operators

Insert binary +, - or * between digits to reach target. Preserve digit order, allow concatenation, forbid leading zeros and respect multiplication precedence.

Example 1:
Input: "123",6
Output: ["1+2+3","1*2*3"]

Example 2:
Input: "105",5
Output: ["1*0+5","10-5"]

Explanation:
Both a sum and a product give 6. In 105 the zero cannot start 05.

Constraints:
    1 to 10 decimal digits. Target fits a signed 32-bit integer.
"""
