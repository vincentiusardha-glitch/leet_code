"""
864. Shortest Path to Get All Keys

From @ collect all lowercase keys in the fewest orthogonal moves. Walls (#) block travel and uppercase locks require matching keys. Return -1 if impossible.

Example 1:
Input: ["@.aA"]
Output: 2

Example 2:
Input: ["@Aa"]
Output: -1

Explanation:
Walk two steps to a. A lock before its only key blocks progress.

Constraints:
    Grid up to 30 by 30, 1 to 6 distinct key and lock pairs. Dots are open.
"""
