"""
301. Remove Invalid Parentheses

Remove the fewest parentheses needed to balance s. Preserve letters and return all distinct optimal results.

Example 1:
Input: "()())()"
Output: ["(())()","()()()"]

Example 2:
Input: ")("
Output: [""]

Explanation:
Deleting one closing parenthesis in two different positions yields two balanced strings. Both reversed brackets must go.

Constraints:
    1 <= len(s) <= 25. Lowercase letters and up to 20 parentheses.
"""
