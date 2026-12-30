r"""
3755. Find Maximum Balanced XOR Subarray Length

Given an integer array nums, return the length of the longest subarray that has a bitwise XOR of zero and contains an equal number of even and odd numbers. If no such subarray exists, return 0.

Example 1:

Input: nums = [3,1,3,2,0]
Output: 4
Explanation:
The subarray [1, 3, 2, 0] has bitwise XOR 1 XOR 3 XOR 2 XOR 0 = 0 and contains 2 even and 2 odd numbers.

Example 2:

Input: nums = [3,2,8,5,4,14,9,15]
Output: 8
Explanation:
The whole array has bitwise XOR 0 and contains 4 even and 4 odd numbers.

Example 3:

Input: nums = [0]
Output: 0
Explanation:
No non-empty subarray satisfies both conditions.

Constraints:

1 <= nums.length <= 10^5
0 <= nums[i] <= 10^9

https://leetcode.com/problems/find-maximum-balanced-xor-subarray-length
"""
# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/3700-3799/3755.Find%20Maximum%20Balanced%20XOR%20Subarray%20Length
