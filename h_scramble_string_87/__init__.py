"""
87. Scramble String

Can recursive splits of s1 into two nonempty parts produce s2 if the parts may swap at each split? Single letters remain unchanged.

Example 1:
Input: "great","rgeat"
Output: True

Example 2:
Input: "abcde","caebd"
Output: False

Explanation:
Split great into gr and eat, then swap g and r. The second pair has no valid split tree.

Constraints:
    Equal lengths from 1 to 30, lowercase English letters.
"""
