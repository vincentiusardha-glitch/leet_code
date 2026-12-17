"""
710. Random Pick with Blacklist

Sample uniformly from [0,n) excluding distinct blacklisted values with one random draw per pick.

Example 1:
Input: 3,[0,2]
Output: 1

Example 2:
Input: 4,[1]
Output: one of 0,2,3

Explanation:
Only 1 survives in the first range. Remapping a forbidden index gives each allowed number one preimage.

Constraints:
    1 <= n <= 10^9, fewer than n and at most 100000 banned integers.
"""
