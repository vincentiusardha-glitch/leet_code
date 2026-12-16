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
