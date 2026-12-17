"""
839. Similar String Groups

Group anagrams connected directly or transitively by swapping at most two positions. Return the number of groups.

Example 1:
Input: ["tars","rats","arts","star"]
Output: 2

Example 2:
Input: ["abc","abc"]
Output: 1

Explanation:
tars links to rats then arts. star remains separate. Equal words need no swap.

Constraints:
    Up to 300 lowercase anagrams, length L up to 300.
"""
