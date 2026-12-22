# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0800-0899/0817.Linked%20List%20Components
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
    def numComponents(self, head: Optional[ListNode], nums: list[int]) -> int:
        ans = 0
        s = set(nums)
        while head:
            while head and head.val not in s:
                head = head.next
            ans += head is not None
            while head and head.val in s:
                head = head.next
        return ans

    def run(self):
        # Time Complexity: O(n+m)
        # Space Complexity: O(m)

        assert self.numComponents(link([0,1,2,3]), [0,1,3]) == 2
