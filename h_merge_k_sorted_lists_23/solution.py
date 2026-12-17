from heapq import heapify, heappop, heappush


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
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        heap = [(head.val, i, head) for i, head in enumerate(lists) if head]
        heapify(heap)
        tail = dummy = ListNode()
        while heap:
            _, i, head = heappop(heap)
            tail.next = head
            tail = head
            if head.next:
                heappush(heap, (head.next.val, i, head.next))
        return dummy.next

    def run(self):
        # Time Complexity: O(k + N log(k+1))
        # Space Complexity: O(k)

        assert values(self.mergeKLists([linked([1, 4]), linked([1, 3]), None])) == [
            1,
            1,
            3,
            4,
        ]
        assert values(self.mergeKLists([])) == []
