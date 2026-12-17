"""
943. Find the Shortest Superstring

Return a shortest string containing every word as a substring. Ties may be broken arbitrarily.

Example 1:
Input: ["abc","bcd"]
Output: "abcd"

Example 2:
Input: ["word"]
Output: "word"

Explanation:
Sharing bc joins abc and bcd. A lone word already covers itself.

Constraints:
    1 to 12 distinct lowercase words of length at most 20. No word contains another.
"""
