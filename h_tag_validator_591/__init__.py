"""
591. Tag Validator

Validate one rooted tag expression. Matching tag names have 1 to 9 uppercase letters. Inside tags, CDATA sections enclose raw text until the first ]]> and other less-than signs must start tags.

Example 1:
Input: "<A><![CDATA[<]]></A>"
Output: True

Example 2:
Input: "<A></A><B></B>"
Output: False

Explanation:
CDATA protects a literal angle bracket. Two top-level elements violate the single-root rule.

Constraints:
    1 to 500 characters.
"""
