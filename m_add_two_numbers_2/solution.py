# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0000-0099/0002.Add%20Two%20Numbers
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
    def addTwoNumbers(
        self, l1: Optional[ListNode], l2: Optional[ListNode]
    ) -> Optional[ListNode]:
        dummy = ListNode()
        carry, curr = 0, dummy
        while l1 or l2 or carry:
            s = (l1.val if l1 else 0) + (l2.val if l2 else 0) + carry
            carry, val = divmod(s, 10)
            curr.next = ListNode(val)
            curr = curr.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        return dummy.next

    def run(self):
        # Time Complexity: O(m+n)
        # Space Complexity: O(m+n)

        assert values(self.addTwoNumbers(link([2, 4, 3]), link([5, 6, 4]))) == [7, 0, 8]
        assert values(self.addTwoNumbers(link([0]), link([0]))) == [0]
        assert values(self.addTwoNumbers(link([9, 9, 9, 9, 9, 9, 9]), link([9, 9, 9, 9]))) == [8, 9, 9, 9, 0, 0, 0, 1]
