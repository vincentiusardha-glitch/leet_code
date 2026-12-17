r"""
1363. Largest Multiple of Three

Given an array of digits digits, return the largest multiple of three that can be formed by concatenating some of the given digits in any order. If there is no answer return an empty string.
Since the answer may not fit in an integer data type, return the answer as a string. Note that the returning answer must not contain unnecessary leading zeros.

Example 1:

Input: digits = [8,1,9]
Output: "981"

Example 2:

Input: digits = [8,6,7,1,0]
Output: "8760"

Example 3:

Input: digits = [1]
Output: ""

Explanation:
All digits sum to 18, so placing them in descending order gives the largest multiple of three.

Constraints:

1 <= digits.length <= 10^4
0 <= digits[i] <= 9

https://leetcode.com/problems/largest-multiple-of-three
"""
# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1300-1399/1363.Largest%20Multiple%20of%20Three
