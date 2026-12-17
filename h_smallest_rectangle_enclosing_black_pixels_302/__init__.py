"""
302. Smallest Rectangle Enclosing Black Pixels

Given a black pixel (x,y), find the area of the smallest axis-aligned rectangle enclosing all black pixels ('1') in a binary image.

Example 1:
Input: [list("0010"),list("0110"),list("0100")],0,2
Output: 6

Example 2:
Input: [["1"]],0,0
Output: 1

Explanation:
Rows 0 through 2 and columns 1 through 2 span six cells. A single pixel occupies one cell.

Constraints:
    1 to 100 rows and columns. All black pixels form one four-connected component.
"""
