# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/1600-1699/1669.Merge%20In%20Between%20Linked%20Lists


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
    def mergeInBetween(
        self, list1: ListNode, a: int, b: int, list2: ListNode
    ) -> ListNode:
        p = q = list1
        for _ in range(a - 1):
            p = p.next
        for _ in range(b):
            q = q.next
        p.next = list2
        while p.next:
            p = p.next
        p.next = q.next
        q.next = None
        return list1

    def run(self):
        # Time Complexity: O(m+n)
        # Space Complexity: O(1)

        assert values(self.mergeInBetween(link([10, 1, 13, 6, 9, 5]), 3, 4, link([1000000, 1000001, 1000002]))) == [10, 1, 13, 1000000, 1000001, 1000002, 5]
        assert values(self.mergeInBetween(link([0, 1, 2, 3, 4, 5, 6]), 2, 5, link([1000000, 1000001, 1000002, 1000003, 1000004]))) == [0, 1, 1000000, 1000001, 1000002, 1000003, 1000004, 6]
