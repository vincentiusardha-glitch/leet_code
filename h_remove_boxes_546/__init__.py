"""
546. Remove Boxes

Remove any consecutive run of k equal boxes for k squared points. Maximize the total score until no boxes remain.

Example 1:
Input: [1,2,1]
Output: 5

Example 2:
Input: [1,1,1]
Output: 9

Explanation:
Removing the middle 2 first joins the two 1 boxes for four more points. A single group scores its length squared.

Constraints:
    1 to 100 boxes with colors numbered 1 through 100.
"""
