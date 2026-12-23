# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2100-2199/2181.Merge%20Nodes%20in%20Between%20Zeros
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
    def mergeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = tail = ListNode()
        s = 0
        cur = head.next
        while cur:
            if cur.val:
                s += cur.val
            else:
                tail.next = ListNode(s)
                tail = tail.next
                s = 0
            cur = cur.next
        return dummy.next

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert values(self.mergeNodes(link([0, 3, 1, 0, 4, 5, 2, 0]))) == [4, 11]
        assert values(self.mergeNodes(link([0, 1, 0, 3, 0, 2, 2, 0]))) == [1, 3, 4]
