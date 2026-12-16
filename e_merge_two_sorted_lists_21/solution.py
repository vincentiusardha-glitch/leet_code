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
