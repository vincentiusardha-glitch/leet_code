"""
295. Find Median from Data Stream

Support addNum and findMedian on a growing integer stream. For even counts return the mean of the middle two.

Example 1:
Input: add 1, add 2, query
Output: 1.5

Example 2:
Input: add 1, add 2, add 3, query
Output: 2

Explanation:
Sorted values 1 and 2 average to 1.5. Adding 3 leaves 2 in the middle.

Constraints:
    At most 50000 calls. Values from -100000 to 100000. Queries follow at least one insertion.
"""
