"""
656. Coin Path

Jump forward 1 to maxJump cells from the first coin to the last. Pay each visited cost and avoid -1. Return the lexicographically smallest cheapest one-based path or an empty list.

Example 1:
Input: [1,-1,2],2
Output: [1,3]

Example 2:
Input: [1,-1,2],1
Output: []

Explanation:
Jumping over the blocked cell costs 1+2. Unit jumps cannot cross it.

Constraints:
    1 to 1000 costs from -1 to 100, first cell valid, positive jump bound.
"""
