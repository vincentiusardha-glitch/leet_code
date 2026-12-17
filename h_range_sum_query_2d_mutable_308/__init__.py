"""
308. Range Sum Query 2D Mutable

Support point assignments and inclusive rectangular sum queries on a mutable integer matrix with zero-based indices.

Example 1:
Input: [[1,2],[3,4]], sumRegion(0,0,1,1)
Output: 10

Example 2:
Input: [[1,2],[3,4]], update(0,1,-1), sumRegion(0,0,1,1)
Output: 7

Explanation:
The four cells sum to 10. Replacing 2 with -1 reduces the sum by 3.

Constraints:
    1 to 200 rows and columns. Values from -1000 to 1000. Up to 10000 operations with valid bounds.
"""
