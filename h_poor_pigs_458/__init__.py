"""
458. Poor Pigs

One bucket is poisoned. Pigs can sample multiple buckets each round and die minutesToDie after tasting poison. Find the fewest pigs needed to identify the bucket within minutesToTest.

Example 1:
Input: 9,15,30
Output: 2

Example 2:
Input: 1,15,15
Output: 0

Explanation:
Two rounds allow three outcomes per pig, so two pigs distinguish nine buckets. One bucket needs no test.

Constraints:
    1 to 1000 buckets, 1 <= minutesToDie <= minutesToTest <= 100.
"""
