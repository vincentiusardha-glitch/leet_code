r"""
3857. Minimum Cost to Split into Ones

You are given an integer n.
In one operation, you may split an integer x into two positive integers a and b such that a + b = x.
The cost of this operation is a * b.
Return an integer denoting the minimum total cost required to split the integer n into n ones.

Example 1:

Input: n = 3
Output: 3
Explanation:
One optimal set of operations is:

x
a
b
a + b
a * b
Cost

3
1
2
3
2
2

2
1
1
2
1
1

Thus, the minimum total cost is 2 + 1 = 3.

Example 2:

Input: n = 4
Output: 6
Explanation:

One optimal set of operations is:

x
a
b
a + b
a * b
Cost

4
2
2
4
4
4

2
1
1
2
1
1

2
1
1
2
1
1

Thus, the minimum total cost is 4 + 1 + 1 = 6.

Constraints:

1 <= n <= 500

https://leetcode.com/problems/minimum-cost-to-split-into-ones
"""
# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3800-3899/3857.Minimum%20Cost%20to%20Split%20into%20Ones
