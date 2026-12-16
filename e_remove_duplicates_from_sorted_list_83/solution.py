from general import ListNode

class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(0)
        result = dummy
        prev_val = None
        while head:
            val = head.val
            if prev_val is None or prev_val != val:
                result.next = head
                result = result.next
                prev_val = val

            head = head.next
        result.next = None
        return dummy.next

    def run(self):
        test_case = [([1,1,2], [1,2]), ([1,1,2,3,3], [1,2,3])]
        for val, result in test_case:
            l1 = ListNode.to_linked_list(val)
            actual = ListNode.to_list(self.deleteDuplicates(l1))
            assert actual == result