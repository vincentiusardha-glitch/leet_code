r"""
1017. Convert to Base -2

Given an integer n, return a binary string representing its representation in base -2.
Note that the returned string should not have leading zeros unless the string is "0".

Example 1:

Input: n = 2
Output: "110"
Explantion: (-2)^2 + (-2)^1 = 2

Example 2:

Input: n = 3
Output: "111"
Explantion: (-2)^2 + (-2)^1 + (-2)^0 = 3

Example 3:

Input: n = 4
Output: "100"
Explantion: (-2)^2 = 4

Constraints:

0 <= n <= 10^9

Explanation:
Positions from right to left have weights 1, -2, 4, -8 and so on.

https://leetcode.com/problems/convert-to-base-2
"""
# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1000-1099/1017.Convert%20to%20Base%20-2
