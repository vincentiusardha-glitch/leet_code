"""
995. Minimum Number of K Consecutive Bit Flips

Flip exactly k consecutive bits per move to make all entries one. Return the fewest moves or -1 if impossible.

Example 1:
Input: [0,1,0],1
Output: 2

Example 2:
Input: [1,1,0],2
Output: -1

Explanation:
Two individual zero bits must flip. The final zero has too little space for a length-two flip.

Constraints:
    Binary array of length up to 100000, 1 <= k <= length.
"""
