"""
Original problem: https://leetcode.com/problems/reverse-linked-list
Worth re-doing
"""

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev, curr = None, head

        while curr:
            nnext = curr.next
            curr.next = prev
            prev, curr = curr, nnext

        return prev
    