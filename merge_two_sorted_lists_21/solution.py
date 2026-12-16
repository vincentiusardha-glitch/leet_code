"""
You are given the heads of two sorted linked lists list1 and list2.
Merge the two lists into one sorted list.
The merged list must contain all the original nodes,
with their links rearranged so that the values are in non-decreasing order.
Return the head of the merged linked list.

Example 1:
Input: list1 = [1,2,4], list2 = [1,3,4]
Output: [1,1,2,3,4,4]

Example 2:
Input: list1 = [], list2 = []
Output: []

Example 3:
Input: list1 = [], list2 = [0]
Output: [0]

Constraints:
    The number of nodes in both lists is in the range [0, 50].
    -100 <= Node.val <= 100
    Both list1 and list2 are sorted in non-decreasing order.

"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    @staticmethod
    def to_linked_list(items):
        dummy = ListNode(0)
        curr = dummy
        for x in items:
            curr.next = ListNode(x)
            curr = curr.next
        return dummy.next

    @staticmethod
    def to_list(head):
        result = []
        while head:
            result.append(head.val)
            head = head.next
        return result

class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        if not list1:
            return list2
        if not list2:
            return list1
        dummy = ListNode(0)
        result = dummy
        while list1 and list2:
            if list1.val <= list2.val:
                result.next = list1
                list1 = list1.next
            else:
                result.next = list2
                list2 = list2.next
            result = result.next
        result.next = list1 if list1 else list2
        return dummy.next

    def run(self):
        test_case = [
            ([1, 2, 4], [1, 3, 4], [1, 1, 2, 3, 4, 4]),
            ([], [], []),
            ([], [0], [0])
        ]
        for list1, list2, result in test_case:
            list_1 = ListNode.to_linked_list(list1)
            list_2 = ListNode.to_linked_list(list2)
            actual = self.mergeTwoLists(list_1, list_2)
            assert ListNode.to_list(actual) == result
