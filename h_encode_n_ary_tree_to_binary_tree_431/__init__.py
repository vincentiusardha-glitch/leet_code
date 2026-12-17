"""
431. Encode N-ary Tree to Binary Tree

Encode an ordered N-ary tree as a binary tree and decode it without losing any child order or values.

Example 1:
Input: 1 with children 2 and 3, where 2 has child 4
Output: [1, null, 2, 4, 3]

Example 2:
Input: empty tree
Output: empty tree

Explanation:
The left link leads to the first child and each right link leads to the next sibling. Empty trees stay empty.

Constraints:
    Up to 10000 nodes with values from 0 to 10000. Tree height is at most 1000.
"""
