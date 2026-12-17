"""
732. My Calendar III

Book half-open intervals and return the maximum simultaneous booking count after each addition.

Example 1:
Input: book [10,20) then [20,30)
Output: [1,1]

Example 2:
Input: then book [15,25)
Output: 2

Explanation:
Adjacent intervals do not overlap. A third spanning their boundary overlaps each separately.

Constraints:
    At most 400 calls with 0 <= startTime < endTime <= 10^9.
"""
