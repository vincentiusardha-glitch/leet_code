"""
332. Reconstruct Itinerary

Use each directed airline ticket once starting at JFK. Return the lexicographically first complete itinerary.

Example 1:
Input: [["JFK","KUL"],["JFK","NRT"],["NRT","JFK"]]
Output: ["JFK","NRT","JFK","KUL"]

Example 2:
Input: [["JFK","LAX"]]
Output: ["JFK","LAX"]

Explanation:
KUL is a dead end and must come last. The second trip has only one leg.

Constraints:
    1 to 300 tickets with three uppercase letters per airport. A complete route exists.
"""
