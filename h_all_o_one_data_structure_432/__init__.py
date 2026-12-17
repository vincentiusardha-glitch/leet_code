"""
432. All O`one Data Structure

Support incrementing and decrementing string counts, deleting zero counts and returning any least or most frequent key. Return an empty string if no key exists.

Example 1:
Input: inc a, inc a, inc b, max
Output: "a"

Example 2:
Input: inc a, dec a, min
Output: ""

Explanation:
Two increments make a the maximum. Removing the only key leaves no minimum.

Constraints:
    At most 50000 operations. Keys contain 1 to 10 lowercase letters. Decrement only existing keys.
"""
