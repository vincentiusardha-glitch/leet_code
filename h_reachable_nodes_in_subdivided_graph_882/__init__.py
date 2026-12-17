"""
882. Reachable Nodes In Subdivided Graph

Each undirected edge [u,v,c] becomes a chain with c new internal vertices. Count all vertices reachable from zero within maxMoves edges.

Example 1:
Input: [[0,1,3]],2,2
Output: 3

Example 2:
Input: [],4,3
Output: 1

Explanation:
Two moves visit zero and two inserted nodes. An isolated start reaches only itself.

Constraints:
    1 to 3000 original nodes, up to 10000 edges, 0 <= c <= 10000 and maxMoves up to 10^9.
"""
