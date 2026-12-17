"""
803. Bricks Falling When Hit

After each hit removes a brick, count other bricks losing their orthogonal connection to the top row. Empty hits do nothing.

Example 1:
Input: [[1,0,0,0],[1,1,1,0]],[[1,0]]
Output: [2]

Example 2:
Input: [[1,0]],[[0,1]]
Output: [0]

Explanation:
Removing the support disconnects two bricks. Hitting an empty cell cannot dislodge anything.

Constraints:
    Binary grid up to 200 by 200, up to 40000 valid hits.
"""
