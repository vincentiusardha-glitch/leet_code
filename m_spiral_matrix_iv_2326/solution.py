# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2300-2399/2326.Spiral%20Matrix%20IV
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next


def link(items):
    head = None
    for item in reversed(items):
        head = ListNode(item, head)
    return head


def values(head):
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def spiralMatrix(self, m: int, n: int, head: Optional[ListNode]) -> list[list[int]]:
        ans = [[-1] * n for _ in range(m)]
        i = j = k = 0
        dirs = (0, 1, 0, -1, 0)
        while 1:
            ans[i][j] = head.val
            head = head.next
            if head is None:
                break
            while 1:
                x, y = i + dirs[k], j + dirs[k + 1]
                if 0 <= x < m and 0 <= y < n and ans[x][y] == -1:
                    i, j = x, y
                    break
                k = (k + 1) % 4
        return ans

    def run(self):
        # Time Complexity: O(mn)
        # Space Complexity: O(mn)

        assert self.spiralMatrix(3, 5, link([3, 0, 2, 6, 8, 1, 7, 9, 4, 2, 5, 5, 0])) == [[3, 0, 2, 6, 8], [5, 0, -1, -1, 1], [5, 2, 4, 9, 7]]
        assert self.spiralMatrix(1, 4, link([0, 1, 2])) == [[0, 1, 2, -1]]
