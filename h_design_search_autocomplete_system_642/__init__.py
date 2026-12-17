"""
642. Design Search Autocomplete System

Suggest up to three sentences matching the typed prefix by decreasing frequency then ASCII order. A hash records the sentence and resets the prefix.

Example 1:
Input: hi:2, hello:1, type h
Output: ["hi","hello"]

Example 2:
Input: type #
Output: []

Explanation:
The more frequent match comes first. A hash ends the current input and returns no matches.

Constraints:
    Up to 100 initial lowercase sentences with spaces, length up to 100 and up to 5000 calls.
"""
