"""
4150. Count Good Arrays

Choose an integer from 1 through nums[i] at each index i. Count distinct
resulting arrays whose adjacent values differ by at most one, modulo 10^9 + 7.

Example 1:
Input: nums = [1, 100, 3]
Output: 5
Explanation: Middle value 1 allows two endings and middle value 2 allows three.

Example 2:
Input: nums = [2, 100, 2]
Output: 9
Explanation: Middle values 1, 2 and 3 allow four, four and one arrays respectively.

Constraints:
1 <= nums.length <= 10^5
1 <= nums[i] <= 100

https://leetcode.com/problems/count-good-arrays/
"""
