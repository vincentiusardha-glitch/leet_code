# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0600-0699/0690.Employee%20Importance


from collections import namedtuple

Employee = namedtuple("Employee", "id importance subordinates")


"""
# Definition for Employee.
class Employee:
    def __init__(self, id: int, importance: int, subordinates: list[int]):
        self.id = id
        self.importance = importance
        self.subordinates = subordinates
"""


class Solution:
    def getImportance(self, employees: list["Employee"], id: int) -> int:
        def dfs(i: int) -> int:
            return d[i].importance + sum(dfs(j) for j in d[i].subordinates)

        d = {e.id: e for e in employees}
        return dfs(id)

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert self.getImportance([Employee(1,5,[2]), Employee(2,3,[])], 1) == 8
