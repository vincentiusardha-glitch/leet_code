"""
321. Create Maximum Number

Form the largest k-digit sequence by interleaving subsequences from two arrays while preserving order within each.

Example 1:
Input: [3,4,6,5],[9,1,2,5,8,3],5
Output: [9,8,6,5,3]

Example 2:
Input: [6,7],[6,0,4],5
Output: [6,7,6,0,4]

Explanation:
Taking 9 from the second array allows 8 and 6 to follow. Tied heads require comparing the remaining digits.

Constraints:
    Each array has 1 to 500 digits. 1 <= k <= m+n.
"""
