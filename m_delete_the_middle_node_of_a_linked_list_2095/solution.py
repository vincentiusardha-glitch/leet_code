# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/2000-2099/2095.Delete%20the%20Middle%20Node%20of%20a%20Linked%20List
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
    def deleteMiddle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(next=head)
        slow, fast = dummy, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        slow.next = slow.next.next
        return dummy.next

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert values(self.deleteMiddle(link([1, 3, 4, 7, 1, 2, 6]))) == [1, 3, 4, 1, 2, 6]
        assert values(self.deleteMiddle(link([1, 2, 3, 4]))) == [1, 2, 4]
        assert values(self.deleteMiddle(link([2, 1]))) == [2]
