"""
913. Cat and Mouse

Mouse at 1 moves first, then cat at 2, alternating along graph edges. Mouse wins at 0, forbidden to cat. Cat wins on contact. Repeated states draw. Return 1 for mouse, 2 for cat or 0 for draw under optimal play.

Example 1:
Input: [[1],[0,2],[1]]
Output: 1

Example 2:
Input: [[2],[2],[0,1]]
Output: 2

Explanation:
The mouse can reach the hole immediately in the first graph. In the second its only move lands on the cat.

Constraints:
    Undirected graph with 3 to 50 vertices and legal moves for both players.
"""
