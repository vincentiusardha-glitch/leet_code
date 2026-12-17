"""
126. Word Ladder II

List all shortest transformations from beginWord to endWord. Change one letter per step and use dictionary words after the start.

Example 1:
Input: "hit","cog",["hot","dot","dog","lot","log","cog"]
Output: [["hit","hot","dot","dog","cog"],["hit","hot","lot","log","cog"]]

Example 2:
Input: "hit","cog",["hot"]
Output: []

Explanation:
After hot the routes through dot and lot tie. Without cog no route can finish.

Constraints:
    1 to 500 distinct lowercase words of equal length L from 1 to 5. Endpoints differ.
"""
