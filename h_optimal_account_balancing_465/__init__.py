"""
465. Optimal Account Balancing

Given payments [sender,receiver,amount], find the minimum transfers required to settle every net balance.

Example 1:
Input: [[0,1,10],[2,0,5]]
Output: 2

Example 2:
Input: [[0,1,5],[1,0,5]]
Output: 0

Explanation:
Two creditors can be paid separately. Opposite payments of equal size cancel.

Constraints:
    1 to 8 payments among IDs 0 to 11, distinct endpoints and amounts from 1 to 100.
"""
