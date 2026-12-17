"""
727. Minimum Window Subsequence

Return the shortest substring of s1 containing s2 as a subsequence. Prefer the earliest start and return empty if impossible.

Example 1:
Input: "abcdebdde","bde"
Output: "bcde"

Example 2:
Input: "ab","ba"
Output: ""

Explanation:
bcde and bdde tie so bcde wins. Reversing the requested order is forbidden.

Constraints:
    Lowercase strings with 1 <= len(s1) <= 20000 and 1 <= len(s2) <= 100.
"""
