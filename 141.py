"""
Original question: https://leetcode.com/problems/linked-list-cycle
Part of Blind 75
"""


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        fast = head
        slow = head

        while fast != None and slow != None:
            slow = slow.next
            fast = fast.next
            if fast is not None:
                fast = fast.next
            if slow != None and fast != None and slow == fast:
                return True

        return False