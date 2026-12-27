"""
Original problem: https://leetcode.com/problems/reverse-linked-list-ii
"""


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        # 1 -> 2 -> 3 -> 4 -> 5, left = 2, right = 4
        dummy = ListNode(-1, next=head)

        ptr = dummy
        joinHead = None
        for _ in range(right):
            ptr = ptr.next

        joinHead = ptr.next
        ptr.next = None
        # By now:
        # dummy: -1 -> 1 -> 2 -> 3 -> None
        # joinHead: 4 -> 5 -> None

        ptr = dummy
        for _ in range(left - 1):
            ptr = ptr.next

        headToBeReversed = ptr.next
        ptr.next = None

        # By now:
        # dummy: -1 -> None: ptr is at the end
        # headToBeReversed: 1 -> 2 -> 3 -> None
        # joinHead: 4 -> 5 -> None

        ptr.next = self.reverse(headToBeReversed)
        while ptr.next:
            ptr = ptr.next

        ptr.next = joinHead

        return dummy.next

    def reverse(self, head: ListNode):
        prev = None
        while head:
            nnext = head.next
            head.next = prev
            prev, head = head, nnext

        return prev
