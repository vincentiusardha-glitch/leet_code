"""
403. Frog Jump

A frog starts at stone zero and jumps forward one unit first. After a jump of length k the next length must be k-1, k or k+1. Can it land on the final stone?

Example 1:
Input: [0,1,3,5,6,8,12,17]
Output: True

Example 2:
Input: [0,1,2,3,4,8,9,11]
Output: False

Explanation:
Jumps 1,2,2,3,4,5 reach 17. The gap from 4 to 8 is too wide.

Constraints:
    2 to 2000 strictly increasing positions beginning at zero, each below 2^31.
"""
