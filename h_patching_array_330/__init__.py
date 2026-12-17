"""
330. Patching Array

Insert the fewest numbers into a sorted positive array so every integer from 1 to n is a subset sum.

Example 1:
Input: [1,3],6
Output: 1

Example 2:
Input: [1,2,2],5
Output: 0

Explanation:
Adding 2 fills the gap before 3 and extends coverage to 6. The second input already covers 1 through 5.

Constraints:
    1 to 1000 elements from 1 to 10000, 1 <= n <= 2^31-1.
"""
