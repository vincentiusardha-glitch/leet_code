"""
269. Alien Dictionary

Infer an alphabet from lexicographically sorted alien words. Return any valid ordering of all distinct letters or an empty string for contradictions.

Example 1:
Input: ["wrt","wrf","er","ett","rftt"]
Output: "wertf"

Example 2:
Input: ["abc","ab"]
Output: ""

Explanation:
The first mismatch in each adjacent pair imposes w before e before r before t before f. A longer prefix cannot come first.

Constraints:
    1 to 100 lowercase words of length 1 to 100.
"""
