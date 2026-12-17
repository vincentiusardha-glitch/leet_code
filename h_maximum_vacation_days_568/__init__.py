"""
568. Maximum Vacation Days

Start in city zero. Each Monday stay or take one directed flight before earning the vacation days for that week in the chosen city. Maximize the total.

Example 1:
Input: [[0,1],[1,0]],[[1,6],[7,1]]
Output: 13

Example 2:
Input: [[0,0],[0,0]],[[1],[7]]
Output: 1

Explanation:
Fly to city one for seven days and back for six. Without flights only city zero is reachable.

Constraints:
    1 to 100 cities and weeks, binary flight matrix with zero diagonal, 0 to 7 vacation days per city per week.
"""
