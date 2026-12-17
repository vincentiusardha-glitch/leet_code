"""
726. Number of Atoms

Count atoms in a valid chemical formula with nested groups and optional integer multipliers. Sort symbols alphabetically and omit counts of one.

Example 1:
Input: "Mg(OH)2"
Output: "H2MgO2"

Example 2:
Input: "K4(ON(SO3)2)2"
Output: "K4N2O14S4"

Explanation:
Two hydroxide groups contribute two each of H and O. Nested groups multiply all inner counts.

Constraints:
    1 to 1000 characters. Counts fit signed 32-bit integers.
"""
