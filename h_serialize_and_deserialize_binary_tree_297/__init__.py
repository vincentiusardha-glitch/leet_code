"""
297. Serialize and Deserialize Binary Tree

Encode any binary tree as a string and reconstruct its values and child positions from that string.

Example 1:
Input: [1,null,-2]
Output: [1,null,-2] after round trip

Example 2:
Input: []
Output: [] after round trip

Explanation:
Breadth-first tokens include missing children so a right child stays on the right. A lone marker means empty.

Constraints:
    0 to 10000 nodes with values between -1000 and 1000.
"""
