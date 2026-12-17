"""
312. Burst Balloons

Burst all balloons in any order to maximize coins. Each burst earns the product of its value and both current neighbors, treating missing neighbors as 1.

Example 1:
Input: [3,1,5,8]
Output: 167

Example 2:
Input: [1,5]
Output: 10

Explanation:
Bursting 1, 5, 3 and 8 earns 15 + 120 + 24 + 8. With two balloons leave 5 for last.

Constraints:
    1 <= len(nums) <= 300, values from 0 to 100.
"""
