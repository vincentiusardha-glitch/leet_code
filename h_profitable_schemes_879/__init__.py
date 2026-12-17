"""
879. Profitable Schemes

Count subsets of jobs using at most n people and earning at least minProfit. Each job uses group[i] people and earns profit[i]. Return modulo 1000000007.

Example 1:
Input: 5,3,[2,2],[2,3]
Output: 2

Example 2:
Input: 1,0,[1],[0]
Output: 2

Explanation:
The second job alone or both together suffice. A zero target includes the empty subset.

Constraints:
    1 to 100 jobs, 1 <= n <= 100, group sizes 1 to 100 and profits and target 0 to 100.
"""
