"""
753. Cracking the Safe

Generate a shortest string containing every length-n word over digits 0 through k-1 as a contiguous substring.

Example 1:
Input: 2,2
Output: "00110"

Example 2:
Input: 1,1
Output: "0"

Explanation:
The windows 00,01,11,10 cover all binary pairs. One digit suffices for a unary alphabet at length one.

Constraints:
    1 <= n <= 4, 1 <= k <= 10, k^n <= 4096.
"""
