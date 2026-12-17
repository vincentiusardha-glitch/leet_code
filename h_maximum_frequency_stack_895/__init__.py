"""
895. Maximum Frequency Stack

Push integers and pop the most frequent value. Break ties by most recent occurrence.

Example 1:
Input: push 5,7,5,7,4,5 then pop
Output: 5

Example 2:
Input: then pop
Output: 7

Explanation:
Five reaches frequency three. After popping it the last tied value pushed was seven.

Constraints:
    At most 20000 operations. Values from 0 to 10^9. Pop requires a nonempty stack.
"""
