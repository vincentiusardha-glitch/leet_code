"""
920. Number of Music Playlists

Count playlists of length goal using every one of n songs. A repeat requires at least k other songs since its last play. Return modulo 1000000007.

Example 1:
Input: 3,3,1
Output: 6

Example 2:
Input: 2,3,1
Output: 2

Explanation:
Three distinct songs can be ordered six ways. With two songs and a cooldown of one only alternating lists work.

Constraints:
    0 <= k < n <= goal <= 100.
"""
