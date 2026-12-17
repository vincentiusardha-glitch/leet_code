"""
428. Serialize and Deserialize N-ary Tree

Convert an ordered N-ary tree to a string and reconstruct the original values and ordered children.

Example 1:
Input: 1 with children 2 and 3, where 2 has child 4
Output: "1 2 2 1 3 0 4 0"

Example 2:
Input: empty tree
Output: ""

Explanation:
Each breadth-first pair stores a value and its child count. An empty tree uses an empty string.

Constraints:
    Up to 10000 nodes, values from 0 to 10000, tree height at most 1000.
"""
