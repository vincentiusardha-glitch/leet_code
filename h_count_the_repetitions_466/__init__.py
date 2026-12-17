"""
466. Count The Repetitions

Find the largest m such that s2 repeated n2*m times is a subsequence of s1 repeated n1 times.

Example 1:
Input: "acb",4,"ab",2
Output: 2

Example 2:
Input: "a",100,"b",1
Output: 0

Explanation:
Each acb supplies one ab. Four copies supply two groups of two. Absent letters prevent a match.

Constraints:
    Lowercase strings of length 1 to 100, 1 <= n1,n2 <= 1000000.
"""
