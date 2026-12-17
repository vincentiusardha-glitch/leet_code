"""
685. Redundant Connection II

A rooted directed tree gained one extra edge. Return the last edge in input order whose deletion restores a rooted tree.

Example 1:
Input: [[1,2],[1,3],[2,3]]
Output: [2,3]

Example 2:
Input: [[1,2],[2,3],[3,1]]
Output: [3,1]

Explanation:
The later parent of 3 can be removed. For a pure cycle remove its last edge.

Constraints:
    3 to 1000 distinct edges on nodes 1 through n without self loops.
"""
