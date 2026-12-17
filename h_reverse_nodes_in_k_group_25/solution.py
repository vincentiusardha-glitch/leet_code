class ListNode:
    def __init__(self, val: int = 0, next: "ListNode | None" = None):
        self.val = val
        self.next = next


def linked(values: list[int]) -> ListNode | None:
    head = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def values(head: ListNode | None) -> list[int]:
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result


class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        before = dummy = ListNode(0, head)
        while True:
            end = before
            for _ in range(k):
                end = end.next
                if not end:
                    return dummy.next
            after = end.next
            prev = after
            current = first = before.next
            while current is not after:
                current.next, prev, current = prev, current, current.next
            before.next = prev
            before = first

    def run(self):
        # Time Complexity: O(n)
        # Space Complexity: O(1)

        assert values(self.reverseKGroup(linked([1, 2, 3]), 2)) == [2, 1, 3]
        assert values(self.reverseKGroup(linked([1, 2]), 1)) == [1, 2]
