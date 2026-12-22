# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0841.Keys%20and%20Rooms


class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        def dfs(i: int):
            if i in vis:
                return
            vis.add(i)
            for j in rooms[i]:
                dfs(j)

        vis = set()
        dfs(0)
        return len(vis) == len(rooms)

    def run(self):
        # Time Complexity: O(V+E)
        # Space Complexity: O(V)

        assert self.canVisitAllRooms([[1], [2], [3], []]) == True
        assert self.canVisitAllRooms([[1, 3], [3, 0, 1], [2], [0]]) == False
