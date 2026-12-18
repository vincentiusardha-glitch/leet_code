r"""
2659. Make Array Empty

You are given an integer array nums containing distinct numbers, and you can perform the following operations until the array is empty:

If the first element has the smallest value, remove it
Otherwise, put the first element at the end of the array.

Return an integer denoting the number of operations it takes to make nums empty.

Example 1:

Input: nums = [3,4,-1]
Output: 5

Operation
Array

1
[4, -1, 3]

2
[-1, 3, 4]

3
[3, 4]

4
[4]

5
[]

Example 2:

Input: nums = [1,2,4,3]
Output: 5

Operation
Array

1
[2, 4, 3]

2
[4, 3]

3
[3, 4]

4
[4]

5
[]

Example 3:

Input: nums = [1,2,3]
Output: 3

Operation
Array

1
[2, 3]

2
[3]

3
[]

Explanation:
Two rotations put -1 first. Removing it and then 3 and 4 takes three more operations.

Constraints:

1 <= nums.length <= 10^5
-109 <= nums[i] <= 10^9
All values in nums are distinct.

https://leetcode.com/problems/make-array-empty
"""
# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2600-2699/2659.Make%20Array%20Empty
