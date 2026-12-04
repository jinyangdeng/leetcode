"""
Original question: https://leetcode.com/problems/remove-nth-node-from-end-of-list
Part of Blind 75
"""


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode(next = head)

        ptr = dummy
        length = 0
        while ptr.next is not None:
            ptr = ptr.next
            length += 1
        
        numTravel = length - n
        ptr = dummy
        for i in range(numTravel):
            ptr = ptr.next
        ptr.next = ptr.next.next

        return dummy.next
        