r"""
2443. Sum of Number and Its Reverse

Given a non-negative integer num, return true if num can be expressed as the sum of any non-negative integer and its reverse, or false otherwise.

Example 1:

Input: num = 443
Output: true
Explanation:
172 + 271 = 443, where 271 is the reverse of 172. Therefore, we return true.

Example 2:

Input: num = 63
Output: false
Explanation:
63 cannot be expressed as the sum of a non-negative integer and its reverse. Therefore, we return false.

Example 3:

Input: num = 181
Output: true
Explanation:
140 + 041 = 181, where 041 represents 41, the reverse of 140. Reversed numbers may contain leading zeros. Therefore, we return true.

Constraints:

0 <= num <= 10^5

https://leetcode.com/problems/sum-of-number-and-its-reverse
"""
# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2400-2499/2443.Sum%20of%20Number%20and%20Its%20Reverse
