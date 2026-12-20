# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0024.Swap%20Nodes%20in%20Pairs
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
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None or head.next is None:
            return head
        t = self.swapPairs(head.next.next)
        p = head.next
        p.next = head
        head.next = t
        return p

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(n)

        assert values(self.swapPairs(link([1, 2, 3, 4]))) == [2, 1, 4, 3]
        assert values(self.swapPairs(link([]))) == []
        assert values(self.swapPairs(link([1]))) == [1]
        assert values(self.swapPairs(link([1, 2, 3]))) == [2, 1, 3]
