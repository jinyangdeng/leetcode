"""
Original problem: https://leetcode.com/problems/rotate-list
"""

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if k == 0 or head is None:
            return head
            
        tail = head
        length = 1
        while tail.next:
            tail = tail.next
            length += 1
        
        k %= length
        if k == 0:
            return head

        ptr = head
        for i in range(length - k - 1):
            ptr = ptr.next

        # oldHead = head
        newHead = ptr.next
        ptr.next = None
        tail.next = head

        return newHead
