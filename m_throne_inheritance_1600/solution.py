# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1600.Throne%20Inheritance
from collections import defaultdict


class ThroneInheritance:

    def __init__(self, kingName: str):
        self.king = kingName
        self.dead = set()
        self.g = defaultdict(list)

    def birth(self, parentName: str, childName: str) -> None:
        self.g[parentName].append(childName)

    def death(self, name: str) -> None:
        self.dead.add(name)

    def getInheritanceOrder(self) -> list[str]:
        def dfs(x: str):
            x not in self.dead and ans.append(x)
            for y in self.g[x]:
                dfs(y)

        ans = []
        dfs(self.king)
        return ans


class Solution:

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        obj = ThroneInheritance('king')
        obj.birth('king', 'andy')
        obj.birth('king', 'bob')
        obj.birth('king', 'catherine')
        obj.birth('andy', 'matthew')
        obj.birth('bob', 'alex')
        obj.birth('bob', 'asha')
        assert obj.getInheritanceOrder() == ['king', 'andy', 'matthew', 'bob', 'alex', 'asha', 'catherine']
        obj.death('bob')
        assert obj.getInheritanceOrder() == ['king', 'andy', 'matthew', 'alex', 'asha', 'catherine']
