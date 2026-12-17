"""
899. Orderly Queue

Move any one of the first k letters to the end repeatedly. Find the lexicographically smallest reachable string.

Example 1:
Input: "cba",1
Output: "acb"

Example 2:
Input: "cba",2
Output: "abc"

Explanation:
With one choice only rotations are possible. Two choices permit adjacent exchanges and sorting.

Constraints:
    1 <= k <= len(s) <= 1000, lowercase letters.
"""
