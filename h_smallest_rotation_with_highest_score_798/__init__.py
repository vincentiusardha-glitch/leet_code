"""
798. Smallest Rotation with Highest Score

Rotate nums left by k places. Score one point for each value no larger than its new index. Return the smallest k with maximum score.

Example 1:
Input: [2,3,1,4,0]
Output: 3

Example 2:
Input: [0,0]
Output: 0

Explanation:
Rotation 3 gives [4,0,2,3,1] and four points. All zeros score equally.

Constraints:
    1 <= n <= 100000, 0 <= nums[i] < n.
"""
