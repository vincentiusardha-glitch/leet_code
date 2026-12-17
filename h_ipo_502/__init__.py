"""
502. IPO

Maximize final capital w by selecting at most k different projects. A project requires its listed capital before starting and adds its profit on completion.

Example 1:
Input: 2,0,[1,2,3],[0,1,1]
Output: 4

Example 2:
Input: 1,0,[5],[1]
Output: 0

Explanation:
The free project unlocks the most profitable project. With no affordable project capital stays unchanged.

Constraints:
    1 <= k,n <= 100000, profits from 0 to 10000, initial and required capital from 0 to 10^9.
"""
