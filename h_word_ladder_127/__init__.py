"""
127. Word Ladder

Return the number of words in a shortest chain changing one letter per step. All words after beginWord must be in wordList. Return zero if unreachable.

Example 1:
Input: "hit","cog",["hot","dot","dog","lot","log","cog"]
Output: 5

Example 2:
Input: "hit","cog",["hot"]
Output: 0

Explanation:
The chain hit, hot, dot, dog, cog uses five words. Without cog the chain is impossible.

Constraints:
    1 to 5000 distinct lowercase words of equal length L from 1 to 10. Endpoints differ.
"""
