"""
749. Contain Virus

Each day quarantine the infected region threatening the most distinct healthy neighbors. Build one wall per exposed edge there, then spread other regions orthogonally. Count total walls.

Example 1:
Input: [[1,1,1],[1,0,1],[1,1,1]]
Output: 4

Example 2:
Input: [[1,1]]
Output: 0

Explanation:
Four edges face the center hole. A full grid has nothing left to protect.

Constraints:
    Binary grid up to 50 by 50. The most threatening active region is unique.
"""
