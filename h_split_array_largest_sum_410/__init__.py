"""
410. Split Array Largest Sum

Partition nums into exactly k nonempty contiguous groups and minimize the largest group sum.

Example 1:
Input: [7,2,5,10,8],2
Output: 18

Example 2:
Input: [1,2,3],3
Output: 3

Explanation:
Splitting before 10 yields sums 14 and 18. With three singletons the largest value decides.

Constraints:
    1 <= n <= 1000, 0 <= nums[i] <= 1000000, 1 <= k <= min(50,n).
"""
