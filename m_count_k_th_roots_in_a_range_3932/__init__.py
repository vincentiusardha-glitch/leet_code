r"""
3932. Count K-th Roots in a Range

You are given three integers l, r, and k.
An integer y is said to be a perfect kth power if there exists an integer x such that y = xk.
Return the number of integers y in the range [l, r] (inclusive) that are perfect kth powers.

Example 1:

Input: l = 1, r = 9, k = 3
Output: 2
Explanation:
The perfect cubes in the range [1, 9] are:

1 = 1^3
8 = 2^3

Hence, the answer is 2.
Example 2:

Input: l = 8, r = 30, k = 2
Output: 3
Explanation:
The perfect squares in the range [8, 30] are:

9 = 3^2
16 = 4^2
25 = 5^2

Hence, the answer is 3.

Constraints:

0 <= l <= r <= 10^9
1 <= k <= 30

https://leetcode.com/problems/count-k-th-roots-in-a-range
"""
# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3900-3999/3932.Count%20K-th%20Roots%20in%20a%20Range
