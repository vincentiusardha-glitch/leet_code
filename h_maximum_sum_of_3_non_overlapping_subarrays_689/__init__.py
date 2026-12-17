"""
689. Maximum Sum of 3 Non-Overlapping Subarrays

Choose three disjoint length-k windows with maximum total sum. Return their zero-based starts, preferring lexicographically smaller triples.

Example 1:
Input: [1,2,1,2,6,7,5,1],2
Output: [0,3,5]

Example 2:
Input: [1,1,1,1],1
Output: [0,1,2]

Explanation:
The windows starting at 0,3,5 sum to 23. Equal sums favor the earliest starts.

Constraints:
    3*k <= n <= 20000, positive values below 65536.
"""
