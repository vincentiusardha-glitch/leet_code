"""
381. Insert Delete GetRandom O(1) - Duplicates allowed

Maintain a multiset with insert, remove one copy and uniformly random selection among occurrences. Insert reports whether the value was absent and remove reports success.

Example 1:
Input: insert 4, insert 4
Output: [True, False]

Example 2:
Input: insert 4, insert 4, remove 4, getRandom
Output: [True, False, True, 4]

Explanation:
A duplicate insertion returns False but stores another copy. Removing once still leaves one copy.

Constraints:
    Up to 200000 operations on signed 32-bit values. Random selection requires a nonempty collection.
"""
