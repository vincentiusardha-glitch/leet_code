"""
770. Basic Calculator IV

Substitute given variables and simplify a polynomial with parentheses, addition, subtraction and multiplication. Format nonzero terms by descending degree then alphabetical factors with explicit coefficients.

Example 1:
Input: "e + 8 - a + 5",["e"],[1]
Output: ["-1*a","14"]

Example 2:
Input: "a - a",[],[]
Output: []

Explanation:
Substituting e=1 combines constants into 14. Identical terms cancel.

Constraints:
    Expression length up to 250, lowercase variable names and integer values.
"""
