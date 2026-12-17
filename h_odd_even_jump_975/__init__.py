"""
975. Odd Even Jump

Count starting positions reaching the last index by alternating forward jumps. Odd jumps choose the smallest value at least the current value, even jumps the greatest no larger. Break ties by earliest index.

Example 1:
Input: [10,13,12,14,15]
Output: 2

Example 2:
Input: [2,3,1,1,4]
Output: 3

Explanation:
Only 14 and 15 succeed in the first array. The 3, the last 1 and 4 work in the second.

Constraints:
    1 to 20000 integers from 0 to 99999.
"""
