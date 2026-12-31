"""
4146. Maximum Score With Switching and Decay Penalties I

Choose one of three states at each step i and collect events[i][state].
The first choice is free. Switching from u to v costs transitionCost[u][v].
Staying in v after k consecutive prior steps there costs k * decay[v].
Return the greatest total reward after penalties.

Example 1:
Input: events = [[9,2,1],[8,3,1],[2,7,1],[9,2,1]],
transitionCost = [[0,1,6],[1,0,6],[6,6,0]], decay = [4,1,1]
Output: 27
Explanation: States 0, 0, 1, 0 earn 33 points with penalties of 4, 1 and 1.

Example 2:
Input: events = [[-1,-4,-4],[-1,-4,-4]],
transitionCost = [[0,5,5],[5,0,5],[5,5,0]], decay = [3,3,3]
Output: -5
Explanation: Both steps are mandatory. Staying in state 0 costs 3.

Constraints:
1 <= events.length <= 1000
Each event has three scores between -10^5 and 10^5 inclusive.
transitionCost is a 3 by 3 matrix with entries from 0 to 10^9 and a zero diagonal.
decay contains three entries between 0 and 10^5 inclusive.

https://leetcode.com/problems/maximum-score-with-switching-and-decay-penalties-i/
"""
