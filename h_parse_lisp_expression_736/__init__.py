"""
736. Parse Lisp Expression

Evaluate valid Lisp expressions with signed integers, variables, binary add and mult, and let with sequential local bindings followed by one result expression.

Example 1:
Input: "(let x 2 (mult x (let x 3 (add x 1))))"
Output: 8

Example 2:
Input: "(let x 3 x (add x 1) x)"
Output: 4

Explanation:
The inner binding shadows x only locally. A repeated binding can use the previous value.

Constraints:
    Up to 2000 characters. Names start with lowercase letters and may include digits. Values fit signed 32-bit integers.
"""
